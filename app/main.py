
from fastapi import FastAPI
from datetime import datetime, timezone

app = FastAPI(
    title="CloudOps API",
    description="AWS DevOps Platform - End to End Project",
    version="1.0.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to CloudOps API",
        "project": "AWS DevOps Platform",
        "version": "1.0.0"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now(timezone.utc).isoformat()
    }


@app.get("/services")
def get_services():
    return {
        "services": [
            {
                "name": "cloudops-api",
                "environment": "development",
                "status": "running"
            }
        ]
    }
@app.get("/version")
def get_version():
    return {
        "application": "CloudOps API",
        "version": "1.0.0",
        "environment": "development"
    }