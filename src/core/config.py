"""
Application configuration
"""
from pydantic import BaseModel
from typing import Optional


class Settings(BaseModel):
    """Application settings"""
    
    app_name: str = "FakeData Generator"
    app_version: str = "1.0.0"
    app_description: str = "Web-based fake data generator for PostgreSQL testing"
    
    # Generation limits
    max_records: int = 1000
    min_records: int = 1
    default_records: int = 100
    
    # Supported locales
    supported_locales: list = ["es_ES", "en_US"]
    default_locale: str = "es_ES"
    
    # Export settings
    export_formats: list = ["csv", "json"]
    
    # API settings
    api_prefix: str = "/api"
    cors_origins: list = ["*"]


settings = Settings()
