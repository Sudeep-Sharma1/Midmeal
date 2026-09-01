"""
Pydantic Schemas for SBR (Seasonal-Budget-Replacement) Engine
"""

from typing import List, Optional
from pydantic import BaseModel, Field


class ReplacementRequest(BaseModel):
    user_id: str
    current_food_id: str
    meal_type: str
    location_state: str = "Tamil Nadu"
    month: str = "January"
    conditions: List[str] = []
    allergies: List[str] = []
    diet_type: str = "Vegetarian"


class ReplacementOption(BaseModel):
    food_id: str
    food_name: str
    portion_g: float
    calories_kcal: float
    protein_g: float
    fiber_g: float
    sodium_mg: float
    cost_inr: float
    cosine_similarity: float
    cost_delta_inr: float  # negative is cheaper
    calorie_delta_kcal: float
    seasonal_tier: str
    clinical_safety: str
    swap_rationale: str


class ReplacementResponse(BaseModel):
    success: bool
    original_food_id: str
    original_food_name: str
    replacement_options: List[ReplacementOption]
