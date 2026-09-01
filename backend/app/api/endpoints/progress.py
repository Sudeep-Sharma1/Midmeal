"""
Real-Time Progress Synchronization Endpoints
"""

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.progress import MealCompletionToggle, DailyProgressResponse
from backend.app.services.progress_service import ProgressService

router = APIRouter()


@router.post("/toggle-meal", response_model=DailyProgressResponse, summary="Real-Time Meal Completion Toggle")
def toggle_meal(toggle_data: MealCompletionToggle, db: Session = Depends(get_db)):
    """
    Updates completion status for a meal item and immediately recalculates daily progress metrics.
    """
    return ProgressService.toggle_meal_completion(db=db, toggle_data=toggle_data)
