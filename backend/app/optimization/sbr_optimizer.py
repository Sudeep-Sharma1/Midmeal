"""
Seasonal-Budget-Replacement (SBR) Optimization Engine
"""

from typing import List, Dict, Any


class SBROptimizer:
    """
    Applies Seasonal, Budget, and Replacement mathematical constraints to meal plans.
    """

    @staticmethod
    def is_in_season(availability_tier: str) -> bool:
        """High and Medium tiers are preferred; Low/Off-Season are penalized or excluded."""
        return availability_tier.lower() in ["high", "medium"]

    @staticmethod
    def check_daily_budget(total_meal_cost: float, max_budget: float) -> bool:
        """Verifies total daily cost does not exceed user's budget."""
        return total_meal_cost <= max_budget
