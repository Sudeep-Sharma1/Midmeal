"""
ArogyaGraph AI Database Models Package
Exports all ORM classes for unified metadata reflection and migrations.
"""

from backend.app.core.database import Base
from backend.app.models.user import (
    User,
    UserProfile,
    UserCondition,
    Allergy,
    UserAllergyMapping,
)
from backend.app.models.food import (
    Food,
    Nutrient,
    FoodNutrient,
)
from backend.app.models.clinical import (
    Disease,
    DiseaseNutrientRule,
    DiseaseFoodRule,
)
from backend.app.models.graph import (
    KnowledgeGraphNode,
    KnowledgeGraphEdge,
    ModelPrediction,
)
from backend.app.models.pricing import (
    SeasonalAvailability,
    FoodPrice,
)
from backend.app.models.meal_plan import (
    MealPlan,
    MealItem,
    FoodReplacement,
)
from backend.app.models.progress import (
    UserFoodHistory,
    MealCompletion,
    DailyProgress,
    WeeklyProgress,
)

__all__ = [
    "Base",
    "User",
    "UserProfile",
    "UserCondition",
    "Allergy",
    "UserAllergyMapping",
    "Food",
    "Nutrient",
    "FoodNutrient",
    "Disease",
    "DiseaseNutrientRule",
    "DiseaseFoodRule",
    "KnowledgeGraphNode",
    "KnowledgeGraphEdge",
    "ModelPrediction",
    "SeasonalAvailability",
    "FoodPrice",
    "MealPlan",
    "MealItem",
    "FoodReplacement",
    "UserFoodHistory",
    "MealCompletion",
    "DailyProgress",
    "WeeklyProgress",
]
