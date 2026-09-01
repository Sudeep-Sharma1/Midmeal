"""
Knowledge Graph and Model Prediction Database Models
"""

from datetime import datetime
from sqlalchemy import Column, Integer, String, Float, DateTime, Text
from backend.app.core.database import Base


class KnowledgeGraphNode(Base):
    __tablename__ = "knowledge_graph_nodes"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    node_id = Column(String(128), unique=True, index=True, nullable=False)  # e.g., Cond:Diabetes_Type_2, Food:F001
    node_type = Column(String(64), index=True, nullable=False)  # User, Condition, Nutrient, Food, Allergen, Region
    label = Column(String(256), nullable=False)
    attributes_json = Column(Text, nullable=True)  # JSON representation of metadata/features
    embedding_dim = Column(Integer, default=64)


class KnowledgeGraphEdge(Base):
    __tablename__ = "knowledge_graph_edges"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    edge_id = Column(String(128), unique=True, index=True, nullable=False)
    source_node_id = Column(String(128), index=True, nullable=False)
    relation_type = Column(String(64), index=True, nullable=False)  # HAS_CONDITION, RESTRICTS, CONTAINS, etc.
    target_node_id = Column(String(128), index=True, nullable=False)
    weight = Column(Float, default=1.0)
    attributes_json = Column(Text, nullable=True)


class ModelPrediction(Base):
    __tablename__ = "model_predictions"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    prediction_id = Column(String(64), unique=True, index=True, nullable=False)
    user_id = Column(String(64), index=True, nullable=False)
    food_id = Column(String(64), index=True, nullable=False)
    clinical_safety_score = Column(Float, nullable=False)  # 0.0 to 1.0
    personal_preference_score = Column(Float, nullable=False)  # 0.0 to 1.0
    overall_rank_score = Column(Float, nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
