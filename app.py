"""
GSMT Ver 7.0 - Ultra-Simple Railway Test
Minimal FastAPI app with no complex dependencies
"""

from fastapi import FastAPI
import os
import json
from datetime import datetime

# Create FastAPI app
app = FastAPI(
    title="GSMT Ver 7.0 API",
    description="Global Stock Market Tracker - Railway Deployment",
    version="7.0.0"
)

# Add basic CORS headers manually
@app.middleware("http")
async def add_cors_header(request, call_next):
    response = await call_next(request)
    response.headers["Access-Control-Allow-Origin"] = "*"
    response.headers["Access-Control-Allow-Methods"] = "*"
    response.headers["Access-Control-Allow-Headers"] = "*"
    return response

@app.options("/{rest_of_path:path}")
async def preflight_handler():
    return {"message": "OK"}

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "GSMT Ver 7.0 API",
        "version": "7.0.0", 
        "status": "healthy",
        "description": "Global Stock Market Tracker",
        "deployment": "railway",
        "timestamp": datetime.now().isoformat(),
        "port": os.environ.get("PORT", "8000"),
        "python_version": f"{os.sys.version_info.major}.{os.sys.version_info.minor}",
        "endpoints": {
            "health": "/health",
            "test": "/test",
            "docs": "/docs"
        }
    }

@app.get("/health")
async def health_check():
    """Health check endpoint for Railway"""
    return {
        "status": "healthy",
        "service": "GSMT Ver 7.0 Backend",
        "version": "7.0.0",
        "timestamp": datetime.now().isoformat(),
        "deployment": "railway",
        "uptime": "running"
    }

@app.get("/test")
async def test_endpoint():
    """Test endpoint"""
    return {
        "test": "success",
        "message": "GSMT Ver 7.0 API is working correctly",
        "railway": "deployment successful",
        "environment": {
            "PORT": os.environ.get("PORT", "not set"),
            "PYTHONPATH": os.environ.get("PYTHONPATH", "not set"),
            "PYTHON_VERSION": os.environ.get("PYTHON_VERSION", "not set")
        }
    }

@app.get("/version")
async def version_info():
    """Version and environment information"""
    import sys
    import platform
    
    return {
        "api_version": "7.0.0",
        "python_version": sys.version,
        "platform": platform.platform(),
        "architecture": platform.machine(),
        "hostname": platform.node(),
        "fastapi": "0.104.1",
        "uvicorn": "0.24.0"
    }

# Simple startup logging
@app.on_event("startup")
async def startup_event():
    print("🚀 GSMT Ver 7.0 API Starting")
    print(f"🐍 Python version: {os.sys.version}")
    print(f"🌐 Port: {os.environ.get('PORT', '8000')}")
    print("✅ Health check active at /health")

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    print(f"🚀 Starting GSMT API on port {port}")
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")