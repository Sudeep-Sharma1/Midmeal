"""
Regional Seasonal Availability and Food Pricing Models (Agmarknet Mandi Dataset 4)
"""

from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class SeasonalAvailability(Base):
    __tablename__ = "seasonal_availability"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    food_id = Column(String(64), ForeignKey("foods.food_id", ondelete="CASCADE"), nullable=False)
    state = Column(String(64), index=True, nullable=False)  # Tamil Nadu, Maharashtra, etc.
    month = Column(String(32), index=True, nullable=False)  # January, February, etc.
    availability_tier = Column(String(32), default="High")  # High, Medium, Low, Off-Season

    food = relationship("Food", back_populates="seasonal_data")


class FoodPrice(Base):
    __tablename__ = "food_prices"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    food_id = Column(String(64), ForeignKey("foods.food_id", ondelete="CASCADE"), nullable=False)
    state = Column(String(64), index=True, nullable=False)
    month = Column(String(32), index=True, nullable=False)
    wholesale_price_per_kg_inr = Column(Float, nullable=False)
    retail_price_per_kg_inr = Column(Float, nullable=False)
    estimated_cost_per_serving_inr = Column(Float, nullable=False)

    food = relationship("Food", back_populates="price_data")
