"""
FastAPI main application
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse, FileResponse
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import logging
from pathlib import Path

from src.core.config import settings
from src.core.database import db_manager
from src.core.exporter import exporter
from src.generators.data_generator import DataGenerator

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description=settings.app_description
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files and templates
app.mount("/static", StaticFiles(directory="src/static"), name="static")
templates = Jinja2Templates(directory="src/templates")


# ============= Pydantic Models =============

class ConnectionRequest(BaseModel):
    host: str
    port: int = 5432
    database: str
    user: str
    password: str


class FieldDefinition(BaseModel):
    name: str
    type: str
    params: Optional[Dict[str, Any]] = {}


class GenerateRequest(BaseModel):
    entity_name: str
    fields: List[FieldDefinition]
    count: int = 100
    locale: str = "es_ES"
    insert_to_db: bool = False


class ExportRequest(BaseModel):
    data: List[Dict[str, Any]]
    filename: str
    format: str = "csv"


# ============= Routes =============

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    """Serve main page"""
    return templates.TemplateResponse("index.html", {
        "request": request,
        "app_name": settings.app_name,
        "version": settings.app_version
    })


@app.get("/api/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "app": settings.app_name,
        "version": settings.app_version
    }


@app.post("/api/database/connect")
async def connect_database(conn: ConnectionRequest):
    """Connect to PostgreSQL database"""
    logger.info(f"Attempting to connect to database: {conn.database}")
    result = db_manager.connect(
        host=conn.host,
        port=conn.port,
        database=conn.database,
        user=conn.user,
        password=conn.password
    )
    
    if not result["success"]:
        raise HTTPException(status_code=400, detail=result["message"])
    
    return result


@app.get("/api/database/status")
async def database_status():
    """Check database connection status"""
    return {
        "connected": db_manager.is_connected(),
        "info": db_manager.get_connection_info()
    }


@app.post("/api/database/disconnect")
async def disconnect_database():
    """Disconnect from database"""
    db_manager.disconnect()
    return {"success": True, "message": "Disconnected from database"}


@app.get("/api/database/tables")
async def get_tables():
    """Get list of tables from connected database"""
    if not db_manager.is_connected():
        raise HTTPException(status_code=400, detail="Not connected to database")
    
    tables = db_manager.get_tables()
    return {"tables": tables, "count": len(tables)}


@app.get("/api/database/tables/{table_name}/columns")
async def get_table_columns(table_name: str):
    """Get columns information for a specific table"""
    if not db_manager.is_connected():
        raise HTTPException(status_code=400, detail="Not connected to database")
    
    columns = db_manager.get_table_columns(table_name)
    return {"table": table_name, "columns": columns, "count": len(columns)}


@app.get("/api/data-types")
async def get_data_types():
    """Get list of available data types for generation"""
    types = DataGenerator.get_available_types()
    return {
        "types": types,
        "count": len(types),
        "supported_locales": settings.supported_locales
    }


@app.post("/api/generate")
async def generate_data(req: GenerateRequest):
    """Generate fake data based on field definitions"""
    # Validate count
    if req.count < settings.min_records or req.count > settings.max_records:
        raise HTTPException(
            status_code=400,
            detail=f"Count must be between {settings.min_records} and {settings.max_records}"
        )
    
    # Validate locale
    if req.locale not in settings.supported_locales:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported locale. Use one of: {settings.supported_locales}"
        )
    
    # Initialize generator
    generator = DataGenerator(locale=req.locale)
    
    # Prepare field definitions
    fields = [field.dict() for field in req.fields]
    
    # Generate data
    try:
        data = generator.generate_batch(fields, req.count)
        
        # Insert to database if requested
        if req.insert_to_db:
            if not db_manager.is_connected():
                raise HTTPException(status_code=400, detail="Not connected to database")
            
            result = db_manager.insert_data(req.entity_name, data)
            if not result["success"]:
                raise HTTPException(status_code=500, detail=result["message"])
        
        return {
            "success": True,
            "message": f"Generated {len(data)} records",
            "data": data[:10],  # Return first 10 for preview
            "total_records": len(data),
            "inserted_to_db": req.insert_to_db
        }
    
    except Exception as e:
        logger.error(f"Error generating data: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/api/export")
async def export_data(req: ExportRequest):
    """Export generated data to file"""
    if not req.data:
        raise HTTPException(status_code=400, detail="No data to export")
    
    if req.format not in settings.export_formats:
        raise HTTPException(
            status_code=400,
            detail=f"Unsupported format. Use one of: {settings.export_formats}"
        )
    
    try:
        result = exporter.export(req.data, req.filename, req.format)
        
        if not result["success"]:
            raise HTTPException(status_code=500, detail=result["message"])
        
        return result
    
    except Exception as e:
        logger.error(f"Error exporting data: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/api/export/download/{filename}")
async def download_export(filename: str):
    """Download exported file"""
    filepath = Path(f"exports/{filename}")
    
    if not filepath.exists():
        raise HTTPException(status_code=404, detail="File not found")
    
    return FileResponse(
        filepath,
        media_type="application/octet-stream",
        filename=filename
    )


@app.get("/api/settings")
async def get_settings():
    """Get application settings and limits"""
    return {
        "max_records": settings.max_records,
        "min_records": settings.min_records,
        "default_records": settings.default_records,
        "supported_locales": settings.supported_locales,
        "export_formats": settings.export_formats
    }


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
