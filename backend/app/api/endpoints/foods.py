"""
Food Catalog, 19-Nutrient Profiling, Search, and Clinical Filtering Endpoints
"""

from typing import Optional, List
from fastapi import APIRouter, Depends, Query, Path, HTTPException
from sqlalchemy.orm import Session
from backend.app.core.database import get_db
from backend.app.services.food_service import FoodService
from backend.app.schemas.food import FoodResponse, FoodListResponse, FoodFilterParams

router = APIRouter()


@router.get("/", response_model=FoodListResponse, summary="Search & Filter Food Catalog (IFCT 2017)")
def list_foods(
    q: Optional[str] = Query(None, description="Search keyword (name, regional name, category, or clinical use)"),
    category: Optional[str] = Query(None, description="Filter by Category (e.g. Millets, Pulses, Leafy Greens)"),
    diet_type: Optional[str] = Query(None, description="Filter by Diet (Vegetarian, Vegan, Eggetarian, Non-Vegetarian)"),
    glycemic_index: Optional[str] = Query(None, description="Filter by GI (Low, Medium, High)"),
    region: Optional[str] = Query(None, description="Filter by Indian Culinary Region"),
    max_calories: Optional[float] = Query(None, description="Maximum energy ceiling (kcal/100g)"),
    min_protein: Optional[float] = Query(None, description="Minimum protein (g/100g)"),
    min_fiber: Optional[float] = Query(None, description="Minimum dietary fiber (g/100g)"),
    max_sodium: Optional[float] = Query(None, description="Maximum sodium cap (mg/100g)"),
    max_potassium: Optional[float] = Query(None, description="Maximum potassium cap (mg/100g)"),
    max_phosphorus: Optional[float] = Query(None, description="Maximum phosphorus cap (mg/100g)"),
    page: int = Query(1, ge=1, description="Page number"),
    page_size: int = Query(20, ge=1, le=100, description="Items per page"),
    db: Session = Depends(get_db)
):
    """
    Search and filter authentic Indian Food Composition (IFCT 2017) items with macro/micronutrient limits.
    """
    filters = FoodFilterParams(
        query=q,
        category=category,
        diet_type=diet_type,
        glycemic_index=glycemic_index,
        region=region,
        max_calories=max_calories,
        min_protein=min_protein,
        min_fiber=min_fiber,
        max_sodium=max_sodium,
        max_potassium=max_potassium,
        max_phosphorus=max_phosphorus
    )
    return FoodService.get_foods(db=db, page=page, page_size=page_size, filters=filters)


@router.get("/categories", response_model=List[str], summary="Get Available Food Categories")
def get_categories(db: Session = Depends(get_db)):
    """Returns all 11 food categories present in the IFCT 2017 catalog."""
    return FoodService.get_categories(db=db)


@router.get("/{food_id}", response_model=FoodResponse, summary="Get Full Food Nutritional Details")
def get_food_details(
    food_id: str = Path(..., description="Unique food ID (e.g. IFCT_MIL_01)"),
    db: Session = Depends(get_db)
):
    """
    Retrieves full 19-nutrient laboratory breakdown, serving details, and clinical suitability notes.
    """
    food = FoodService.get_food_by_id(food_id=food_id, db=db)
    if not food:
        raise HTTPException(status_code=404, detail=f"Food item with ID {food_id} not found.")
    return food
