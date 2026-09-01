"""
Pydantic Schemas for Comprehensive 10-Step User Onboarding and Real-Time Profile Updates
"""

from typing import List, Optional, Dict, Any, Union
from pydantic import BaseModel, Field, field_validator


class ConditionDetailInput(BaseModel):
    condition_id: str = Field(..., description="Unique condition code (e.g., Diabetes_Type_2, CKD, Hypertension)")
    condition_name: Optional[str] = None
    severity_stage: Optional[str] = "Default"  # e.g., Stage 3b for CKD
    specific_metrics: Optional[Dict[str, Any]] = None  # e.g., {"hba1c": 7.4, "blood_pressure": "140/90"}
    notes: Optional[str] = None


class UserOnboardingInput(BaseModel):
    # Step 1: Personal
    name: str = Field(..., min_length=1, max_length=128, example="Ramesh Kumar")
    age: int = Field(..., ge=18, le=100, example=47)
    gender: str = Field(..., example="Male")
    height_cm: float = Field(..., ge=100.0, le=250.0, example=165.0)
    weight_kg: float = Field(..., ge=25.0, le=250.0, example=78.0)

    # Step 2: Lifestyle
    activity_level: str = Field(..., example="Moderate")  # Sedentary, Light, Moderate, Active, Heavy
    exercise_frequency: Optional[str] = "3-4 days/week"
    daily_steps: Optional[int] = Field(default=5000, ge=0, le=50000)
    sleep_hours: Optional[float] = Field(default=7.5, ge=3.0, le=16.0)

    # Step 3: Medical Conditions (supports both strings and ConditionDetailInput)
    conditions: List[Union[ConditionDetailInput, str]] = Field(default_factory=list)

    # Step 4: Allergies (standard + custom)
    allergies: List[str] = Field(default_factory=list, example=["peanut"])
    custom_allergies: Optional[List[str]] = Field(default_factory=list)

    # Step 5: Diet
    diet_type: str = Field(..., example="Vegetarian")  # Vegetarian, Vegan, Non-Vegetarian, Eggetarian, Jain, Custom

    # Step 6: Food Preferences
    food_likes: Optional[List[str]] = Field(default_factory=list)
    food_dislikes: Optional[List[str]] = Field(default_factory=list)
    food_avoids: Optional[List[str]] = Field(default_factory=list)

    # Step 7: Location
    country: Optional[str] = "India"
    location_state: str = Field(..., example="Tamil Nadu")
    region_city: Optional[str] = "Chennai"
    current_month: Optional[str] = "January"

    # Step 8: Budget
    daily_budget_inr: float = Field(..., ge=40.0, le=2000.0, example=250.0)
    weekly_budget_inr: Optional[float] = None

    # Step 9: Meal Schedule
    num_meals: Optional[int] = Field(default=4, ge=2, le=6)
    breakfast_time: Optional[str] = "08:30 AM"
    lunch_time: Optional[str] = "01:30 PM"
    snack_time: Optional[str] = "05:30 PM"
    dinner_time: Optional[str] = "08:30 PM"

    # Step 10: Goal
    health_goal: Optional[str] = Field(
        default="Disease-Focused Nutrition Management",
        example="Disease-Focused Nutrition Management"
    )

    @field_validator("conditions", mode="before")
    def normalize_conditions(cls, v):
        if not v:
            return []
        normalized = []
        for item in v:
            if isinstance(item, str):
                normalized.append(ConditionDetailInput(condition_id=item, condition_name=item.replace("_", " ")))
            elif isinstance(item, dict):
                normalized.append(ConditionDetailInput(**item))
            elif isinstance(item, ConditionDetailInput):
                normalized.append(item)
        return normalized

    @field_validator("gender")
    def validate_gender(cls, v):
        valid = ["male", "female", "other"]
        if v.lower().strip() not in valid:
            raise ValueError(f"Gender must be one of {valid}")
        return v.capitalize()

    @field_validator("activity_level")
    def validate_activity(cls, v):
        valid = ["sedentary", "light", "moderate", "active", "heavy"]
        if v.lower().strip() not in valid:
            raise ValueError(f"Activity level must be one of {valid}")
        return v.capitalize()


# Alias for legacy compatibility
UserProfileCreate = UserOnboardingInput


class UserProfileUpdate(BaseModel):
    name: Optional[str] = None
    age: Optional[int] = Field(None, ge=18, le=100)
    gender: Optional[str] = None
    height_cm: Optional[float] = Field(None, ge=100.0, le=250.0)
    weight_kg: Optional[float] = Field(None, ge=25.0, le=250.0)
    activity_level: Optional[str] = None
    exercise_frequency: Optional[str] = None
    daily_steps: Optional[int] = None
    sleep_hours: Optional[float] = None
    conditions: Optional[List[Union[ConditionDetailInput, str]]] = None
    allergies: Optional[List[str]] = None
    custom_allergies: Optional[List[str]] = None
    diet_type: Optional[str] = None
    food_likes: Optional[List[str]] = None
    food_dislikes: Optional[List[str]] = None
    food_avoids: Optional[List[str]] = None
    location_state: Optional[str] = None
    region_city: Optional[str] = None
    current_month: Optional[str] = None
    daily_budget_inr: Optional[float] = Field(None, ge=40.0, le=2000.0)
    weekly_budget_inr: Optional[float] = None
    num_meals: Optional[int] = None
    breakfast_time: Optional[str] = None
    lunch_time: Optional[str] = None
    snack_time: Optional[str] = None
    dinner_time: Optional[str] = None
    health_goal: Optional[str] = None


class UserProfileCalculated(BaseModel):
    user_id: str
    name: str
    age: int
    gender: str
    height_cm: float
    weight_kg: float
    bmi: float
    bmi_category: str
    activity_level: str
    exercise_frequency: str
    daily_steps: int
    sleep_hours: float
    diet_type: str
    location_state: str
    region_city: str
    current_month: str
    daily_budget_inr: float
    weekly_budget_inr: float
    num_meals: int
    meal_times: Dict[str, str]
    health_goal: str
    conditions: List[Dict[str, Any]]
    allergies: List[str]
    food_likes: List[str]
    food_dislikes: List[str]
    food_avoids: List[str]

    # Dynamically calculated clinical targets
    bmr_kcal: float
    tdee_kcal: float
    calorie_target_kcal: float
    protein_target_g: float
    fiber_target_g: float
    sodium_limit_mg: float
    potassium_target_mg: float
    carbs_target_g: float
    fat_target_g: float
    clinical_deficit_applied_pct: float
    clinical_rationale_notes: List[str]


class UserResponse(BaseModel):
    user_id: str
    name: str
    email: Optional[str] = None
    is_active: bool
    profile: Optional[UserProfileCalculated] = None

    class Config:
        from_attributes = True
