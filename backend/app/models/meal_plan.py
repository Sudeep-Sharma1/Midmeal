"""
Meal Plan, Meal Item, and Food Replacement Database Models
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class MealPlan(Base):
    __tablename__ = "meal_plans"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    plan_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    title = Column(String(128), default="Personalized 4-Meal Plan")
    plan_type = Column(String(32), default="Daily")  # Daily, 7-Day
    day_name = Column(String(32), default="Monday")  # Monday .. Sunday or Day 1
    total_calories_kcal = Column(Float, default=0.0)
    total_protein_g = Column(Float, default=0.0)
    total_carbs_g = Column(Float, default=0.0)
    total_fat_g = Column(Float, default=0.0)
    total_fiber_g = Column(Float, default=0.0)
    total_sodium_mg = Column(Float, default=0.0)
    total_potassium_mg = Column(Float, default=0.0)
    total_cost_inr = Column(Float, default=0.0)
    budget_target_inr = Column(Float, default=250.0)
    is_clinically_validated = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)

    user = relationship("User", back_populates="meal_plans")
    items = relationship("MealItem", back_populates="meal_plan", cascade="all, delete-orphan")


class MealItem(Base):
    __tablename__ = "meal_items"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    item_id = Column(String(64), unique=True, index=True, nullable=False)
    plan_id = Column(String(64), ForeignKey("meal_plans.plan_id", ondelete="CASCADE"), nullable=False)
    meal_type = Column(String(32), nullable=False)  # Breakfast, Lunch, Evening Snack, Dinner
    food_id = Column(String(64), nullable=False)
    food_name = Column(String(256), nullable=False)
    portion_g = Column(Float, default=100.0)
    calories_kcal = Column(Float, nullable=False)
    protein_g = Column(Float, nullable=False)
    carbs_g = Column(Float, nullable=False)
    fat_g = Column(Float, nullable=False)
    fiber_g = Column(Float, nullable=False)
    sodium_mg = Column(Float, nullable=False)
    potassium_mg = Column(Float, nullable=False)
    cost_inr = Column(Float, nullable=False)
    glycemic_index_category = Column(String(32), default="Low")
    clinical_rationale = Column(Text, nullable=True)
    order_index = Column(Integer, default=0)

    meal_plan = relationship("MealPlan", back_populates="items")


class FoodReplacement(Base):
    __tablename__ = "food_replacements"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    replacement_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    original_food_id = Column(String(64), nullable=False)
    original_food_name = Column(String(256), nullable=False)
    replaced_food_id = Column(String(64), nullable=False)
    replaced_food_name = Column(String(256), nullable=False)
    cosine_similarity = Column(Float, nullable=False)  # >= 0.90
    cost_difference_inr = Column(Float, nullable=False)  # negative means saved money
    calorie_difference_kcal = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
