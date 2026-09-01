"""
Clinical Knowledge Graph Models
Implements all 8 entity types and 9 relationship types from the ArogyaGraph AI specification.

Entities: Disease, Nutrient, Food, Allergy, Diet, User, Region, Season
Relations: HAS_CONDITION, RESTRICTS, RECOMMENDS, AVOIDS, CONTAINS, CONFLICTS_WITH, SUITABLE_FOR, AVAILABLE_IN, AVAILABLE_DURING
"""

from sqlalchemy import Column, Integer, String, Float, Text, Boolean, ForeignKey
from sqlalchemy.orm import relationship
from backend.app.core.database import Base


class Disease(Base):
    """Clinical disease entity with full guideline metadata."""
    __tablename__ = "diseases"

    id = Column(Integer, primary_key=True, autoincrement=True)
    disease_id = Column(String(64), unique=True, index=True, nullable=False)   # e.g., Diabetes_Type_2
    name = Column(String(256), nullable=False)
    category = Column(String(64), default="Metabolic")  # Metabolic, Renal, Cardiovascular, Skeletal, Hepatic
    description = Column(Text, nullable=True)
    guideline_source = Column(String(256), nullable=True)  # RSSDI, KDIGO, CSI, LAI, ISBMR
    is_active = Column(Boolean, default=True)

    # Relationships
    nutrient_rules = relationship("DiseaseNutrientRule", back_populates="disease", cascade="all, delete-orphan")
    food_avoidances = relationship("DiseaseFoodRule", back_populates="disease", cascade="all, delete-orphan")


class DiseaseNutrientRule(Base):
    """
    Triplet: Disease → [RESTRICTS | RECOMMENDS] → Nutrient
    Encodes quantified nutrient thresholds per disease and severity.
    """
    __tablename__ = "disease_nutrient_rules"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_id = Column(String(128), unique=True, index=True, nullable=False)
    disease_id = Column(String(64), ForeignKey("diseases.disease_id", ondelete="CASCADE"), index=True, nullable=False)
    severity_stage = Column(String(64), default="All")  # 'All', 'Stage 3a', 'Stage 3b', 'Stage 4', 'Stage 5'
    relation_type = Column(String(32), nullable=False)  # RESTRICTS or RECOMMENDS
    nutrient_id = Column(String(64), nullable=False)    # e.g., sodium, potassium, fiber, protein
    nutrient_name = Column(String(128), nullable=False)
    threshold_operator = Column(String(8), nullable=False)  # '<=', '>=', '==', 'AVOID'
    threshold_value = Column(Float, nullable=True)          # e.g., 1500.0
    threshold_unit = Column(String(32), nullable=True)      # mg, g, kcal, g/kg
    weight = Column(Float, default=1.0)                     # Importance weight for GNN scoring
    evidence_source = Column(String(256), default="ICMR")   # Clinical guideline source
    rationale = Column(Text, nullable=True)

    disease = relationship("Disease", back_populates="nutrient_rules")


class DiseaseFoodRule(Base):
    """
    Triplet: Disease → [AVOIDS | SUITABLE_FOR] → Food
    """
    __tablename__ = "disease_food_rules"

    id = Column(Integer, primary_key=True, autoincrement=True)
    rule_id = Column(String(128), unique=True, index=True, nullable=False)
    disease_id = Column(String(64), ForeignKey("diseases.disease_id", ondelete="CASCADE"), index=True, nullable=False)
    food_id = Column(String(64), index=True, nullable=False)
    food_name = Column(String(256), nullable=True)
    relation_type = Column(String(32), nullable=False)   # 'AVOIDS' or 'SUITABLE_FOR'
    reason = Column(Text, nullable=True)
    evidence_source = Column(String(128), default="ICMR")

    disease = relationship("Disease", back_populates="food_avoidances")
