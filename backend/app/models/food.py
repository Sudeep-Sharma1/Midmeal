"""
Food and Nutrient Database Models (Comprehensive IFCT 2017 schema with 19 parameters)
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey, Text, Boolean
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class Food(Base):
    __tablename__ = "foods"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    food_id = Column(String(64), unique=True, index=True, nullable=False)  # e.g., F001, IFCT_101
    name = Column(String(256), index=True, nullable=False)
    regional_name = Column(String(256), nullable=True)  # Hindi/Tamil/etc. name
    category = Column(String(128), index=True, nullable=False)  # Millets, Cereals, Pulses, Dairy, Leafy Greens, etc.
    diet_type = Column(String(64), default="Vegetarian", index=True)  # Vegetarian, Vegan, Non-Vegetarian, Eggetarian, Jain
    region = Column(String(128), default="All-India", index=True)  # South India, North India, West India, East India, All-India

    # 19 Nutritional Parameters (per 100g)
    calories_kcal = Column(Float, default=0.0, index=True)
    protein_g = Column(Float, default=0.0, index=True)
    carbs_g = Column(Float, default=0.0)
    fat_g = Column(Float, default=0.0)
    fiber_g = Column(Float, default=0.0, index=True)
    sugar_g = Column(Float, default=0.0)
    sodium_mg = Column(Float, default=0.0, index=True)
    potassium_mg = Column(Float, default=0.0, index=True)
    phosphorus_mg = Column(Float, default=0.0, index=True)
    calcium_mg = Column(Float, default=0.0)
    iron_mg = Column(Float, default=0.0)

    # Glycemic & Culinary Parameters
    glycemic_index_category = Column(String(32), default="Medium", index=True)  # Low, Medium, High
    glycemic_index_value = Column(Float, nullable=True)
    serving_size_g = Column(Float, default=100.0)
    preparation_style = Column(String(128), default="Boiled/Steamed")
    allergens = Column(String(256), default="")  # comma-separated, e.g. "peanut,dairy"
    suitability_summary = Column(Text, nullable=True)  # e.g. "Safe for Diabetes, Hypertension; Restricted in CKD Stage 4"
    is_active = Column(Boolean, default=True)

    # Relationships
    nutrients = relationship("FoodNutrient", back_populates="food", cascade="all, delete-orphan")
    seasonal_data = relationship("SeasonalAvailability", back_populates="food", cascade="all, delete-orphan")
    price_data = relationship("FoodPrice", back_populates="food", cascade="all, delete-orphan")


class Nutrient(Base):
    __tablename__ = "nutrients"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    nutrient_id = Column(String(64), unique=True, index=True, nullable=False)  # e.g., energy, protein, fiber, sodium
    name = Column(String(128), nullable=False)
    unit = Column(String(32), default="g")  # kcal, g, mg, mcg
    category = Column(String(64), default="Macronutrient")  # Macronutrient, Mineral, Vitamin
    description = Column(Text, nullable=True)

    food_links = relationship("FoodNutrient", back_populates="nutrient")


class FoodNutrient(Base):
    __tablename__ = "food_nutrients"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    food_id = Column(String(64), ForeignKey("foods.food_id", ondelete="CASCADE"), nullable=False)
    nutrient_id = Column(String(64), ForeignKey("nutrients.nutrient_id", ondelete="CASCADE"), nullable=False)
    amount_per_100g = Column(Float, nullable=False)

    food = relationship("Food", back_populates="nutrients")
    nutrient = relationship("Nutrient", back_populates="food_links")
