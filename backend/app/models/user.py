"""
User and Profile Database Models (Comprehensive 10-Step Onboarding & Clinical Metadata)
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(64), unique=True, index=True, nullable=False)
    name = Column(String(128), nullable=False)
    email = Column(String(128), unique=True, index=True, nullable=True)
    is_active = Column(Boolean, default=True)
    created_at = Column(DateTime, default=datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    profile = relationship("UserProfile", back_populates="user", uselist=False, cascade="all, delete-orphan")
    conditions = relationship("UserCondition", back_populates="user", cascade="all, delete-orphan")
    allergies = relationship("UserAllergyMapping", back_populates="user", cascade="all, delete-orphan")
    meal_plans = relationship("MealPlan", back_populates="user", cascade="all, delete-orphan")
    food_history = relationship("UserFoodHistory", back_populates="user", cascade="all, delete-orphan")
    meal_completions = relationship("MealCompletion", back_populates="user", cascade="all, delete-orphan")
    daily_progress_logs = relationship("DailyProgress", back_populates="user", cascade="all, delete-orphan")


class UserProfile(Base):
    __tablename__ = "user_profiles"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), unique=True, nullable=False)
    
    # Step 1: Personal Demographics & Anthropometrics
    age = Column(Integer, nullable=False)
    gender = Column(String(32), nullable=False)
    height_cm = Column(Float, nullable=False)
    weight_kg = Column(Float, nullable=False)
    bmi = Column(Float, nullable=False)
    bmi_category = Column(String(64), nullable=False)  # Underweight, Normal (Asia-Pacific), Overweight, Obese

    # Step 2: Lifestyle
    activity_level = Column(String(64), nullable=False)  # Sedentary, Light, Moderate, Active, Heavy
    exercise_frequency = Column(String(64), default="3-4 days/week")
    daily_steps = Column(Integer, default=5000)
    sleep_hours = Column(Float, default=7.5)

    # Step 5: Dietary Preference
    diet_type = Column(String(64), nullable=False)  # Vegetarian, Vegan, Non-Vegetarian, Eggetarian, Jain, Custom

    # Step 6: Food Preferences (Searchable tags stored as JSON or comma-separated strings)
    food_likes = Column(Text, nullable=True)
    food_dislikes = Column(Text, nullable=True)
    food_avoids = Column(Text, nullable=True)

    # Step 7: Location
    country = Column(String(64), default="India")
    location_state = Column(String(64), nullable=False)  # Tamil Nadu, Maharashtra, etc.
    region_city = Column(String(128), default="Chennai")
    current_month = Column(String(32), default="January")

    # Step 8: Financial Budget
    daily_budget_inr = Column(Float, nullable=False)  # e.g., 250.0
    weekly_budget_inr = Column(Float, nullable=True)

    # Step 9: Meal Logistics & Timing
    num_meals = Column(Integer, default=4)
    breakfast_time = Column(String(32), default="08:30 AM")
    lunch_time = Column(String(32), default="01:30 PM")
    snack_time = Column(String(32), default="05:30 PM")
    dinner_time = Column(String(32), default="08:30 PM")

    # Step 10: Health Goal
    health_goal = Column(String(128), default="Disease-Focused Nutrition Management")

    # Computed Clinical Targets (Mifflin-St Jeor + ICMR Clinical Rules)
    bmr_kcal = Column(Float, nullable=False)
    tdee_kcal = Column(Float, nullable=False)
    calorie_target_kcal = Column(Float, nullable=False)
    protein_target_g = Column(Float, nullable=False)
    fiber_target_g = Column(Float, nullable=False)
    sodium_limit_mg = Column(Float, nullable=False)
    potassium_target_mg = Column(Float, nullable=False)
    carbs_target_g = Column(Float, default=200.0)
    fat_target_g = Column(Float, default=45.0)

    user = relationship("User", back_populates="profile")


class UserCondition(Base):
    __tablename__ = "user_conditions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    condition_id = Column(String(64), nullable=False)  # e.g., Diabetes_Type_2, Hypertension, CKD
    condition_name = Column(String(128), nullable=False)
    severity_stage = Column(String(64), default="Default")  # e.g., Stage 3b for CKD, Grade 2 for NAFLD
    details_json = Column(Text, nullable=True)  # JSON for condition-specific metrics (e.g. HbA1c: 7.8, BP: 145/95)
    diagnosed_date = Column(DateTime, nullable=True)
    notes = Column(Text, nullable=True)

    user = relationship("User", back_populates="conditions")


class Allergy(Base):
    __tablename__ = "allergies"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    allergy_id = Column(String(64), unique=True, index=True, nullable=False)  # e.g., peanut, lactose, gluten
    name = Column(String(128), nullable=False)
    category = Column(String(64), nullable=True)
    is_custom = Column(Boolean, default=False)
    description = Column(Text, nullable=True)


class UserAllergyMapping(Base):
    __tablename__ = "user_allergies"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    user_id = Column(String(64), ForeignKey("users.user_id", ondelete="CASCADE"), nullable=False)
    allergy_id = Column(String(64), nullable=False)
    allergy_name = Column(String(128), nullable=True)

    user = relationship("User", back_populates="allergies")
