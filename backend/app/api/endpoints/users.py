"""
User Onboarding, Profile Management, and Real-Time Editing Endpoints
"""

import uuid
from typing import Dict, Any
from fastapi import APIRouter, Depends, HTTPException, Path, status
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.schemas.user import (
    UserOnboardingInput,
    UserProfileUpdate,
    UserProfileCalculated,
    UserResponse
)
from backend.app.services.user_service import UserService

router = APIRouter()


@router.post("/calculate-targets", response_model=Dict[str, Any], summary="Instant Target Calculation")
@router.post("/calculate-profile", response_model=Dict[str, Any], summary="Legacy Calculate Profile Alias")
def calculate_targets(data: UserOnboardingInput):
    """
    Calculates Asian-Indian BMI, BMR, TDEE, Calorie Target, and clinical macro/micro nutrient bounds
    on-the-fly from incoming inputs without requiring database persistence.
    """
    conditions_payload = []
    for c in data.conditions:
        if isinstance(c, str):
            conditions_payload.append({
                "condition_id": c,
                "condition_name": c.replace("_", " "),
                "severity_stage": "Default",
                "specific_metrics": {},
            })
        else:
            conditions_payload.append({
                "condition_id": c.condition_id,
                "condition_name": c.condition_name or c.condition_id.replace("_", " "),
                "severity_stage": c.severity_stage or "Default",
                "specific_metrics": c.specific_metrics or {},
            })

    return UserService.compute_clinical_targets(
        age=data.age,
        gender=data.gender,
        height_cm=data.height_cm,
        weight_kg=data.weight_kg,
        activity_level=data.activity_level,
        conditions=conditions_payload,
        health_goal=data.health_goal or "Disease-Focused Nutrition Management"
    )


@router.post("/onboarding", response_model=UserProfileCalculated, status_code=status.HTTP_201_CREATED, summary="10-Step User Onboarding Registration")
def complete_onboarding(onboarding_in: UserOnboardingInput, db: Session = Depends(get_db)):
    """
    Creates a new user profile with complete 10-step demographic, lifestyle, clinical,
    dietary, allergy, location, budget, and meal schedule information.
    """
    user_id = f"U_{uuid.uuid4().hex[:8]}"
    return UserService.create_user_profile(user_id=user_id, onboarding_data=onboarding_in, db=db)


@router.get("/{user_id}", response_model=UserProfileCalculated, summary="Get Full User Profile & Clinical Targets")
def get_user_profile(user_id: str = Path(..., description="User ID"), db: Session = Depends(get_db)):
    """
    Retrieves user profile along with all computed nutritional limits and clinical notes.
    """
    try:
        return UserService.get_calculated_profile(user_id=user_id, db=db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.patch("/{user_id}", response_model=UserProfileCalculated, summary="Edit Profile & Immediately Recalculate Dependent Targets")
def update_user_profile(
    update_in: UserProfileUpdate,
    user_id: str = Path(..., description="User ID"),
    db: Session = Depends(get_db)
):
    """
    Updates any user attribute (e.g. Weight, Conditions, Allergies, Activity, Budget)
    and immediately recalculates all dependent variables (BMI, BMR, TDEE, Calorie deficit, Protein quota, Sodium limit).
    """
    try:
        return UserService.update_user_profile(user_id=user_id, update_data=update_in, db=db)
    except ValueError as e:
        raise HTTPException(status_code=404, detail=str(e))
