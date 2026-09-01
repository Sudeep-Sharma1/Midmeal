"""
Progress Tracking, Meal Completion, and Food History Models
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Boolean
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class UserFoodHistory(Base):
    __tablename__ = "user_food_history"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    food_id = Column(String(64), nullable=False)
    food_name = Column(String(256), nullable=False)
    meal_type = Column(String(32), nullable=False)
    consumed_date = Column(DateTime, default=datetime.utcnow)
    portion_g = Column(Float, default=100.0)

    user = relationship("User", back_populates="food_history")


class MealCompletion(Base):
    __tablename__ = "meal_completion"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    completion_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    plan_id = Column(String(64), nullable=False)
    item_id = Column(String(64), nullable=False)
    meal_type = Column(String(32), nullable=False)
    is_completed = Column(Boolean, default=False)
    completed_at = Column(DateTime, nullable=True)

    user = relationship("User", back_populates="meal_completions")


class DailyProgress(Base):
    __tablename__ = "daily_progress"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    log_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    date_str = Column(String(32), index=True, nullable=False)  # YYYY-MM-DD
    target_calories_kcal = Column(Float, default=2000.0)
    consumed_calories_kcal = Column(Float, default=0.0)
    target_protein_g = Column(Float, default=60.0)
    consumed_protein_g = Column(Float, default=0.0)
    target_fiber_g = Column(Float, default=35.0)
    consumed_fiber_g = Column(Float, default=0.0)
    target_sodium_mg = Column(Float, default=1500.0)
    consumed_sodium_mg = Column(Float, default=0.0)
    daily_budget_inr = Column(Float, default=250.0)
    actual_spent_inr = Column(Float, default=0.0)
    meals_completed_count = Column(Integer, default=0)
    total_meals_count = Column(Integer, default=4)
    adherence_percentage = Column(Float, default=0.0)

    user = relationship("User", back_populates="daily_progress_logs")


class WeeklyProgress(Base):
    __tablename__ = "weekly_progress"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    week_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    start_date_str = Column(String(32), nullable=False)
    end_date_str = Column(String(32), nullable=False)
    average_adherence_pct = Column(Float, default=0.0)
    average_daily_calories_kcal = Column(Float, default=0.0)
    average_daily_fiber_g = Column(Float, default=0.0)
    average_daily_sodium_mg = Column(Float, default=0.0)
    total_weekly_spend_inr = Column(Float, default=0.0)
    total_savings_inr = Column(Float, default=0.0)
