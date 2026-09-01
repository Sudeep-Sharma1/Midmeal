"""
ArogyaGraph AI Pydantic Schemas Package
"""

from backend.app.schemas.user import (
    ConditionDetailInput,
    UserOnboardingInput,
    UserProfileUpdate,
    UserProfileCalculated,
    UserResponse,
)
from backend.app.schemas.food import (
    NutrientAmount,
    FoodBase,
    FoodResponse,
    FoodListResponse,
)
from backend.app.schemas.clinical import (
    ClinicalRuleResponse,
    ConditionDetail,
)
from backend.app.schemas.recommendation import (
    MealItemSchema,
    DailyMealPlanSchema,
    RecommendationRequest,
    RecommendationResponse,
)
from backend.app.schemas.sbr import (
    ReplacementRequest,
    ReplacementOption,
    ReplacementResponse,
)
from backend.app.schemas.progress import (
    MealCompletionToggle,
    DailyProgressResponse,
    WeeklyProgressResponse,
)

__all__ = [
    "ConditionDetailInput",
    "UserOnboardingInput",
    "UserProfileUpdate",
    "UserProfileCalculated",
    "UserResponse",
    "NutrientAmount",
    "FoodBase",
    "FoodResponse",
    "FoodListResponse",
    "ClinicalRuleResponse",
    "ConditionDetail",
    "MealItemSchema",
    "DailyMealPlanSchema",
    "RecommendationRequest",
    "RecommendationResponse",
    "ReplacementRequest",
    "ReplacementOption",
    "ReplacementResponse",
    "MealCompletionToggle",
    "DailyProgressResponse",
    "WeeklyProgressResponse",
]
