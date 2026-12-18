
import os
from datetime import UTC, datetime

from fastapi import FastAPI

APP_ENV = os.getenv("APP_ENV", "development")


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
        "timestamp": datetime.now(UTC).isoformat()
    }


@app.get("/services")
def get_services():
    return {
        "services": [
            {
                "name": "cloudops-api",
                "environment": APP_ENV,
                "status": "running"
            }
        ]
    }


@app.get("/version")
def get_version():
    return {
        "application": "CloudOps API",
        "version": "1.0.0",
        "environment": APP_ENV
    }
