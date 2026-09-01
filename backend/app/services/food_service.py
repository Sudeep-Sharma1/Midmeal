"""
Food Service - Comprehensive IFCT Food Catalog, Search, Filtering, and Nutrition Profiling
"""

from typing import List, Optional, Dict, Any
from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from backend.app.models.food import Food, Nutrient, FoodNutrient
from backend.app.models.pricing import FoodPrice, SeasonalAvailability
from backend.app.schemas.food import (
    FoodResponse,
    FoodListResponse,
    NutrientAmount,
    FoodFilterParams,
    FoodCreate
)


class FoodService:
    @staticmethod
    def get_foods(
        db: Session,
        page: int = 1,
        page_size: int = 20,
        filters: Optional[FoodFilterParams] = None
    ) -> FoodListResponse:
        """
        Retrieves paginated food items with multi-criteria search and clinical filtering.
        """
        query = db.query(Food).filter(Food.is_active == True)

        if filters:
            # 1. Keyword search (Name, Regional Name, Category, Suitability)
            if filters.query:
                q_str = f"%{filters.query.strip().lower()}%"
                query = query.filter(
                    or_(
                        Food.name.ilike(q_str),
                        Food.regional_name.ilike(q_str),
                        Food.category.ilike(q_str),
                        Food.suitability_summary.ilike(q_str)
                    )
                )

            # 2. Category filter
            if filters.category and filters.category != "All":
                query = query.filter(Food.category.ilike(filters.category))

            # 3. Diet Type filter
            if filters.diet_type and filters.diet_type != "All":
                query = query.filter(Food.diet_type.ilike(filters.diet_type))

            # 4. Glycemic Index filter
            if filters.glycemic_index and filters.glycemic_index != "All":
                query = query.filter(Food.glycemic_index_category.ilike(filters.glycemic_index))

            # 5. Region filter
            if filters.region and filters.region != "All":
                query = query.filter(
                    or_(
                        Food.region.ilike(f"%{filters.region}%"),
                        Food.region == "All-India"
                    )
                )

            # 6. Nutrient Threshold Bounds
            if filters.max_calories is not None:
                query = query.filter(Food.calories_kcal <= filters.max_calories)
            if filters.min_protein is not None:
                query = query.filter(Food.protein_g >= filters.min_protein)
            if filters.min_fiber is not None:
                query = query.filter(Food.fiber_g >= filters.min_fiber)
            if filters.max_sodium is not None:
                query = query.filter(Food.sodium_mg <= filters.max_sodium)
            if filters.max_potassium is not None:
                query = query.filter(Food.potassium_mg <= filters.max_potassium)
            if filters.max_phosphorus is not None:
                query = query.filter(Food.phosphorus_mg <= filters.max_phosphorus)

            # 7. Allergen Exclusion
            if filters.exclude_allergens:
                for alg in filters.exclude_allergens:
                    clean_alg = alg.strip().lower()
                    if clean_alg:
                        query = query.filter(~Food.allergens.ilike(f"%{clean_alg}%"))

        total_count = query.count()
        total_pages = (total_count + page_size - 1) // page_size if total_count > 0 else 1
        skip = (page - 1) * page_size
        foods = query.offset(skip).limit(page_size).all()

        items = [FoodService._map_food_to_response(f, db) for f in foods]

        return FoodListResponse(
            total_count=total_count,
            page=page,
            page_size=page_size,
            total_pages=total_pages,
            items=items
        )

    @staticmethod
    def get_food_by_id(food_id: str, db: Session) -> Optional[FoodResponse]:
        """Retrieves detailed food profile including complete 19-nutrient breakdown."""
        food = db.query(Food).filter(Food.food_id == food_id).first()
        if not food:
            return None
        return FoodService._map_food_to_response(food, db, detailed=True)

    @staticmethod
    def get_categories(db: Session) -> List[str]:
        """Returns distinct food categories in the catalog."""
        categories = db.query(Food.category).distinct().all()
        return sorted([c[0] for c in categories if c[0]])

    @staticmethod
    def _map_food_to_response(food: Food, db: Session, detailed: bool = False) -> FoodResponse:
        nutrients = []
        if detailed:
            nut_records = db.query(FoodNutrient).filter(FoodNutrient.food_id == food.food_id).all()
            nut_meta = {n.nutrient_id: (n.name, n.unit) for n in db.query(Nutrient).all()}
            for nr in nut_records:
                name, unit = nut_meta.get(nr.nutrient_id, (nr.nutrient_id.capitalize(), "g"))
                nutrients.append(NutrientAmount(
                    nutrient_id=nr.nutrient_id,
                    name=name,
                    amount_per_100g=nr.amount_per_100g,
                    unit=unit
                ))

        # Price lookup
        price_record = db.query(FoodPrice).filter(FoodPrice.food_id == food.food_id).first()
        cost_serving = price_record.estimated_cost_per_serving_inr if price_record else round(food.calories_kcal * 0.12, 1)

        return FoodResponse(
            food_id=food.food_id,
            name=food.name,
            regional_name=food.regional_name,
            category=food.category,
            diet_type=food.diet_type,
            region=food.region or "All-India",
            calories_kcal=food.calories_kcal,
            protein_g=food.protein_g,
            carbs_g=food.carbs_g,
            fat_g=food.fat_g,
            fiber_g=food.fiber_g,
            sugar_g=food.sugar_g,
            sodium_mg=food.sodium_mg,
            potassium_mg=food.potassium_mg,
            phosphorus_mg=food.phosphorus_mg,
            calcium_mg=food.calcium_mg,
            iron_mg=food.iron_mg,
            glycemic_index_category=food.glycemic_index_category,
            glycemic_index_value=food.glycemic_index_value,
            serving_size_g=food.serving_size_g,
            preparation_style=food.preparation_style,
            allergens=food.allergens or "",
            suitability_summary=food.suitability_summary or "",
            cost_per_serving_inr=cost_serving,
            seasonal_availability="High",
            nutrients=nutrients
        )
