"""
Database connection and management
"""
from sqlalchemy import create_engine, inspect, text
from sqlalchemy.orm import sessionmaker
from sqlalchemy.exc import SQLAlchemyError
from typing import Dict, List, Optional, Any
import logging

logger = logging.getLogger(__name__)


class DatabaseManager:
    """Manages PostgreSQL database connections and operations"""
    
    def __init__(self):
        self.engine = None
        self.session_maker = None
        self.connection_string = None
    
    def connect(self, host: str, port: int, database: str, user: str, password: str) -> Dict[str, Any]:
        """
        Establish connection to PostgreSQL database
        
        Args:
            host: Database host
            port: Database port
            database: Database name
            user: Username
            password: Password
        
        Returns:
            Dict with success status and message
        """
        try:
            self.connection_string = f"postgresql://{user}:{password}@{host}:{port}/{database}"
            self.engine = create_engine(self.connection_string, pool_pre_ping=True)
            
            # Test connection
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            
            self.session_maker = sessionmaker(bind=self.engine)
            
            logger.info(f"Successfully connected to database: {database}")
            return {"success": True, "message": f"Connected to {database}"}
        
        except SQLAlchemyError as e:
            logger.error(f"Database connection error: {str(e)}")
            return {"success": False, "message": f"Connection failed: {str(e)}"}
    
    def disconnect(self):
        """Close database connection"""
        if self.engine:
            self.engine.dispose()
            self.engine = None
            self.session_maker = None
            logger.info("Database connection closed")
    
    def is_connected(self) -> bool:
        """Check if database is connected"""
        if not self.engine:
            return False
        try:
            with self.engine.connect() as conn:
                conn.execute(text("SELECT 1"))
            return True
        except:
            return False
    
    def get_tables(self) -> List[str]:
        """
        Get list of all tables in the database
        
        Returns:
            List of table names
        """
        if not self.engine:
            return []
        
        try:
            inspector = inspect(self.engine)
            tables = inspector.get_table_names()
            logger.info(f"Found {len(tables)} tables in database")
            return tables
        except SQLAlchemyError as e:
            logger.error(f"Error getting tables: {str(e)}")
            return []
    
    def get_table_columns(self, table_name: str) -> List[Dict[str, str]]:
        """
        Get columns information for a specific table
        
        Args:
            table_name: Name of the table
        
        Returns:
            List of dicts with column info (name, type, nullable, default)
        """
        if not self.engine:
            return []
        
        try:
            inspector = inspect(self.engine)
            columns = inspector.get_columns(table_name)
            
            result = []
            for col in columns:
                result.append({
                    "name": col["name"],
                    "type": str(col["type"]),
                    "nullable": col.get("nullable", True),
                    "default": str(col.get("default", "")) if col.get("default") else None
                })
            
            logger.info(f"Retrieved {len(result)} columns from table {table_name}")
            return result
        
        except SQLAlchemyError as e:
            logger.error(f"Error getting columns for {table_name}: {str(e)}")
            return []
    
    def insert_data(self, table_name: str, data: List[Dict]) -> Dict[str, Any]:
        """
        Insert generated data into database table
        
        Args:
            table_name: Target table name
            data: List of dictionaries with data to insert
        
        Returns:
            Dict with success status and message
        """
        if not self.engine:
            return {"success": False, "message": "Not connected to database"}
        
        try:
            with self.engine.connect() as conn:
                # Build column names and placeholders
                if not data:
                    return {"success": False, "message": "No data to insert"}
                
                columns = list(data[0].keys())
                placeholders = ", ".join([f":{col}" for col in columns])
                column_names = ", ".join(columns)
                
                insert_query = text(
                    f"INSERT INTO {table_name} ({column_names}) VALUES ({placeholders})"
                )
                
                # Execute batch insert
                conn.execute(insert_query, data)
                conn.commit()
                
                logger.info(f"Inserted {len(data)} rows into {table_name}")
                return {
                    "success": True,
                    "message": f"Successfully inserted {len(data)} rows",
                    "rows": len(data)
                }
        
        except SQLAlchemyError as e:
            logger.error(f"Error inserting data: {str(e)}")
            return {"success": False, "message": f"Insert failed: {str(e)}"}
    
    def get_connection_info(self) -> Dict[str, Any]:
        """Get current connection information"""
        if not self.engine:
            return {"connected": False}
        
        try:
            # Parse connection string to get info (without password)
            parts = self.connection_string.replace("postgresql://", "").split("@")
            user_info = parts[0].split(":")[0] if len(parts) > 0 else ""
            host_info = parts[1] if len(parts) > 1 else ""
            
            return {
                "connected": True,
                "user": user_info,
                "host": host_info.split(":")[0] if ":" in host_info else host_info.split("/")[0],
                "database": host_info.split("/")[-1] if "/" in host_info else ""
            }
        except:
            return {"connected": self.is_connected()}


# Global database manager instance
db_manager = DatabaseManager()
