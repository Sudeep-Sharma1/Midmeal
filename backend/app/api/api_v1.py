"""
ArogyaGraph AI API v1 Aggregator Router
"""

from fastapi import APIRouter
from backend.app.api.endpoints import (
    health,
    users,
    foods,
    clinical,
    recommendations,
    sbr,
    graph,
    progress,
)

api_router = APIRouter()

api_router.include_router(health.router, tags=["System Health"])
api_router.include_router(users.router, prefix="/users", tags=["Users & Intake Engine"])
api_router.include_router(foods.router, prefix="/foods", tags=["Food Composition & IFCT"])
api_router.include_router(clinical.router, prefix="/clinical", tags=["Clinical Rules & Guidelines"])
api_router.include_router(recommendations.router, prefix="/recommendations", tags=["GNN Recommendations"])
api_router.include_router(sbr.router, prefix="/sbr", tags=["SBR & Ingredient Replacements"])
api_router.include_router(graph.router, prefix="/graph", tags=["Knowledge Graph Visualizer"])
api_router.include_router(progress.router, prefix="/progress", tags=["Progress & State Synchronization"])
