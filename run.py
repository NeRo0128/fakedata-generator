#!/usr/bin/env python3
"""
Run script for FakeData Generator
"""
import uvicorn

if __name__ == "__main__":
    print("🎲 Starting FakeData Generator...")
    print("📍 Server: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/docs")
    print("\nPress CTRL+C to stop\n")
    
    uvicorn.run(
        "src.main:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )
