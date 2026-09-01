"""
Base Interfaces for Nutrition and Meal Recommendation
"""

from abc import ABC, abstractmethod
from backend.app.schemas.user import UserProfileCalculated
from backend.app.schemas.recommendation import DailyMealPlanSchema


class BaseMealRecommender(ABC):
    """Abstract Base Class for Meal Recommenders."""

    @abstractmethod
    def generate_daily_plan(self, user_profile: UserProfileCalculated, day_name: str = "Monday") -> DailyMealPlanSchema:
        raise NotImplementedError("Subclasses must implement generate_daily_plan().")

    @abstractmethod
    def generate_weekly_plan(self, user_profile: UserProfileCalculated) -> list[DailyMealPlanSchema]:
        raise NotImplementedError("Subclasses must implement generate_weekly_plan().")
