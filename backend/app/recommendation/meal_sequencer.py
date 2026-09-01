"""
Temporal 4-Meal Sequencer and 7-Day Habit Decay Planner
"""

import math
from typing import List, Dict, Set
from backend.app.schemas.user import UserProfileCalculated


class MealSequencer:
    """
    Allocates daily calories across 4 meals:
    - Breakfast: 25%
    - Lunch: 35%
    - Evening Snack: 10%
    - Dinner: 30%
    """

    MEAL_DISTRIBUTION = {
        "Breakfast": 0.25,
        "Lunch": 0.35,
        "Evening Snack": 0.10,
        "Dinner": 0.30,
    }

    @classmethod
    def get_meal_targets(cls, total_calories_kcal: float) -> Dict[str, float]:
        return {
            meal: round(total_calories_kcal * ratio, 1)
            for meal, ratio in cls.MEAL_DISTRIBUTION.items()
        }

    @staticmethod
    def calculate_repetition_penalty(
        food_id: str,
        consumed_history: List[str],
        decay_rate: float = 0.3,
        penalty_lambda: float = 40.0
    ) -> float:
        """
        Calculates exponential habit penalty: Sum [ lambda * exp(-alpha * k) ] for past occurrences.
        """
        penalty = 0.0
        for k, prev_food_id in enumerate(consumed_history, 1):
            if prev_food_id == food_id:
                penalty += penalty_lambda * math.exp(-decay_rate * k)
        return round(penalty, 2)
