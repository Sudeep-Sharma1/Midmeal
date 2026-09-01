"""
Database Models & Schema Integrity Tests
Verifies all 20 required entities are registered in SQLAlchemy metadata.
"""

from backend.app.core.database import Base


def test_database_table_count():
    """Verifies that all required tables exist in metadata."""
    tables = Base.metadata.tables.keys()
    
    required_tables = [
        "users",
        "user_profiles",
        "user_conditions",
        "allergies",
        "user_allergies",
        "foods",
        "nutrients",
        "food_nutrients",
        "clinical_rules",
        "knowledge_graph_nodes",
        "knowledge_graph_edges",
        "seasonal_availability",
        "food_prices",
        "meal_plans",
        "meal_items",
        "food_replacements",
        "user_food_history",
        "meal_completion",
        "daily_progress",
        "weekly_progress",
        "model_predictions"
    ]

    for table in required_tables:
        assert table in tables, f"Missing table: {table}"
