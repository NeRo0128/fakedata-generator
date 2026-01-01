"""
Export functionality for generated data
"""
import pandas as pd
import json
from typing import List, Dict, Any
from pathlib import Path
import logging

logger = logging.getLogger(__name__)


class DataExporter:
    """Handles exporting generated data to various formats"""
    
    def __init__(self, output_dir: str = "exports"):
        """
        Initialize exporter
        
        Args:
            output_dir: Directory for exported files
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)
        logger.info(f"DataExporter initialized with output_dir: {output_dir}")
    
    def export_to_csv(self, data: List[Dict[str, Any]], filename: str) -> Dict[str, Any]:
        """
        Export data to CSV file
        
        Args:
            data: List of dictionaries to export
            filename: Output filename (without extension)
        
        Returns:
            Dict with success status and file path
        """
        try:
            if not data:
                return {"success": False, "message": "No data to export"}
            
            df = pd.DataFrame(data)
            filepath = self.output_dir / f"{filename}.csv"
            df.to_csv(filepath, index=False, encoding="utf-8")
            
            logger.info(f"Exported {len(data)} records to CSV: {filepath}")
            return {
                "success": True,
                "message": f"Exported to {filepath.name}",
                "filepath": str(filepath),
                "records": len(data)
            }
        
        except Exception as e:
            logger.error(f"Error exporting to CSV: {str(e)}")
            return {"success": False, "message": f"Export failed: {str(e)}"}
    
    def export_to_json(self, data: List[Dict[str, Any]], filename: str, pretty: bool = True) -> Dict[str, Any]:
        """
        Export data to JSON file
        
        Args:
            data: List of dictionaries to export
            filename: Output filename (without extension)
            pretty: Whether to format JSON with indentation
        
        Returns:
            Dict with success status and file path
        """
        try:
            if not data:
                return {"success": False, "message": "No data to export"}
            
            filepath = self.output_dir / f"{filename}.json"
            
            with open(filepath, "w", encoding="utf-8") as f:
                if pretty:
                    json.dump(data, f, indent=2, ensure_ascii=False, default=str)
                else:
                    json.dump(data, f, ensure_ascii=False, default=str)
            
            logger.info(f"Exported {len(data)} records to JSON: {filepath}")
            return {
                "success": True,
                "message": f"Exported to {filepath.name}",
                "filepath": str(filepath),
                "records": len(data)
            }
        
        except Exception as e:
            logger.error(f"Error exporting to JSON: {str(e)}")
            return {"success": False, "message": f"Export failed: {str(e)}"}
    
    def export(self, data: List[Dict[str, Any]], filename: str, format: str = "csv") -> Dict[str, Any]:
        """
        Export data to specified format
        
        Args:
            data: List of dictionaries to export
            filename: Output filename (without extension)
            format: Export format ('csv' or 'json')
        
        Returns:
            Dict with success status and file path
        """
        format = format.lower()
        
        if format == "csv":
            return self.export_to_csv(data, filename)
        elif format == "json":
            return self.export_to_json(data, filename)
        else:
            return {"success": False, "message": f"Unsupported format: {format}"}


# Global exporter instance
exporter = DataExporter()
