"""
Pydantic Schemas for Progress Tracking and Real-Time State Sync
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class MealCompletionToggle(BaseModel):
    user_id: str
    plan_id: str
    item_id: str
    meal_type: str
    is_completed: bool


class DailyProgressResponse(BaseModel):
    user_id: str
    date_str: str
    target_calories_kcal: float
    consumed_calories_kcal: float
    remaining_calories_kcal: float
    target_protein_g: float
    consumed_protein_g: float
    target_fiber_g: float
    consumed_fiber_g: float
    target_sodium_mg: float
    consumed_sodium_mg: float
    daily_budget_inr: float
    actual_spent_inr: float
    budget_remaining_inr: float
    meals_completed_count: int
    total_meals_count: int
    adherence_percentage: float


class WeeklyProgressResponse(BaseModel):
    user_id: str
    days: List[DailyProgressResponse]
    average_adherence_pct: float
    total_spend_inr: float
    total_savings_inr: float
