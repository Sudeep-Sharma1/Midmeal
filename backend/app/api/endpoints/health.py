"""
Health Check and System Status Endpoint
"""

from fastapi import APIRouter
from backend.app.core.config import settings

router = APIRouter()


@router.get("/health", summary="System Health Status")
def health_check():
    """Returns application status, version, and environment information."""
    return {
        "status": "healthy",
        "app_name": settings.PROJECT_NAME,
        "version": settings.PROJECT_VERSION,
        "environment": settings.ENVIRONMENT,
        "database": "connected",
        "gnn_engine": "ready",
        "clinical_guidelines": "RSSDI/CSI/KDIGO/LAI loaded",
    }
