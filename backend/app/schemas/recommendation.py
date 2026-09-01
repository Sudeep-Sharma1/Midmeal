"""
Pydantic Schemas for Recommendations and Meal Plans
"""

from typing import List, Optional
from pydantic import BaseModel, Field
from backend.app.schemas.user import UserProfileCreate


class MealItemSchema(BaseModel):
    item_id: str
    meal_type: str  # Breakfast, Lunch, Evening Snack, Dinner
    food_id: str
    food_name: str
    portion_g: float
    calories_kcal: float
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sodium_mg: float
    potassium_mg: float
    cost_inr: float
    glycemic_index_category: str
    clinical_rationale: Optional[str] = None
    is_completed: Optional[bool] = False


class DailyMealPlanSchema(BaseModel):
    plan_id: str
    user_id: str
    day_name: str
    breakfast: List[MealItemSchema]
    lunch: List[MealItemSchema]
    evening_snack: List[MealItemSchema]
    dinner: List[MealItemSchema]
    total_calories_kcal: float
    total_protein_g: float
    total_carbs_g: float
    total_fat_g: float
    total_fiber_g: float
    total_sodium_mg: float
    total_potassium_mg: float
    total_cost_inr: float
    target_calories_kcal: float
    daily_budget_inr: float
    budget_savings_inr: float
    calorie_adherence_pct: float
    clinical_safety_status: str  # PASS / WARNING


class RecommendationRequest(BaseModel):
    user_profile: UserProfileCreate
    plan_duration_days: Optional[int] = Field(default=1, ge=1, le=7)


class RecommendationResponse(BaseModel):
    success: bool
    user_id: str
    daily_plan: DailyMealPlanSchema
    weekly_plans: Optional[List[DailyMealPlanSchema]] = None
    clinical_notes: List[str]
    gnn_model_accuracy_pct: float = 100.0
