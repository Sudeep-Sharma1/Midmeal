"""
Pydantic Schemas for Food Catalog, 19 Nutrient Metrics, and Query Filters
"""

from typing import List, Optional, Dict, Any
from pydantic import BaseModel, Field


class NutrientAmount(BaseModel):
    nutrient_id: str
    name: str
    amount_per_100g: float
    unit: str


class FoodBase(BaseModel):
    food_id: str
    name: str
    regional_name: Optional[str] = None
    category: str
    diet_type: str = "Vegetarian"
    region: Optional[str] = "All-India"
    serving_size_g: float = 100.0
    preparation_style: str = "Boiled/Steamed"
    allergens: Optional[str] = ""
    glycemic_index_category: str = "Medium"
    glycemic_index_value: Optional[float] = None


class FoodCreate(FoodBase):
    calories_kcal: float
    protein_g: float
    carbs_g: float
    fat_g: float
    fiber_g: float
    sugar_g: Optional[float] = 0.0
    sodium_mg: float
    potassium_mg: float
    phosphorus_mg: float
    calcium_mg: float
    iron_mg: float
    suitability_summary: Optional[str] = None


class FoodResponse(FoodBase):
    calories_kcal: float = 0.0
    protein_g: float = 0.0
    carbs_g: float = 0.0
    fat_g: float = 0.0
    fiber_g: float = 0.0
    sugar_g: float = 0.0
    sodium_mg: float = 0.0
    potassium_mg: float = 0.0
    phosphorus_mg: float = 0.0
    calcium_mg: float = 0.0
    iron_mg: float = 0.0
    suitability_summary: Optional[str] = None
    cost_per_serving_inr: Optional[float] = 25.0
    seasonal_availability: Optional[str] = "High"
    nutrients: Optional[List[NutrientAmount]] = []

    class Config:
        from_attributes = True


class FoodListResponse(BaseModel):
    total_count: int
    page: int
    page_size: int
    total_pages: int
    items: List[FoodResponse]


class FoodFilterParams(BaseModel):
    query: Optional[str] = None
    category: Optional[str] = None
    diet_type: Optional[str] = None
    glycemic_index: Optional[str] = None
    region: Optional[str] = None
    max_calories: Optional[float] = None
    min_protein: Optional[float] = None
    min_fiber: Optional[float] = None
    max_sodium: Optional[float] = None
    max_potassium: Optional[float] = None
    max_phosphorus: Optional[float] = None
    exclude_allergens: Optional[List[str]] = None
