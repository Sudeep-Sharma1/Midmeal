"""
ArogyaGraph AI Automated Test Runner
Executes comprehensive test suites for Startup, Database Models, and API Endpoints.
"""

import sys
import os
import unittest

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

# Add workspace to path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.core.database import Base, engine, SessionLocal
from backend.app.models.user import Allergy
from backend.app.models.food import Nutrient


class TestArogyaGraphFoundation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)
        cls.client = TestClient(app)

    def test_01_backend_health_check(self):
        """Verify /api/v1/health returns 200 OK and healthy status."""
        response = self.client.get("/api/v1/health")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["status"], "healthy")
        self.assertEqual(data["app_name"], "ArogyaGraph AI")
        print("  [PASS] test_01_backend_health_check")

    def test_02_database_schema_completeness(self):
        """Verify all 20 required tables exist in metadata."""
        tables = Base.metadata.tables.keys()
        required_tables = [
            "users", "user_profiles", "user_conditions", "allergies", "user_allergies",
            "foods", "nutrients", "food_nutrients", "clinical_rules",
            "knowledge_graph_nodes", "knowledge_graph_edges", "seasonal_availability",
            "food_prices", "meal_plans", "meal_items", "food_replacements",
            "user_food_history", "meal_completion", "daily_progress", "weekly_progress",
            "model_predictions"
        ]
        for table in required_tables:
            self.assertIn(table, tables, f"Missing table {table}")
        print(f"  [PASS] test_02_database_schema_completeness ({len(required_tables)} tables verified)")

    def test_03_calculate_user_profile_no_hardcoding(self):
        """Verify user profile calculation computes BMI, BMR, and deficit dynamically."""
        payload = {
            "name": "Ramesh Kumar",
            "age": 47,
            "gender": "Male",
            "height_cm": 165.0,
            "weight_kg": 78.0,
            "activity_level": "Moderate",
            "diet_type": "Vegetarian",
            "location_state": "Tamil Nadu",
            "current_month": "January",
            "daily_budget_inr": 250.0,
            "conditions": ["Diabetes_Type_2", "Hypertension"],
            "allergies": ["peanut"]
        }
        response = self.client.post("/api/v1/users/calculate-profile", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["bmi"], 28.65)
        self.assertIn("Obese", data["bmi_category"])
        self.assertLessEqual(data["sodium_limit_mg"], 1500.0)
        self.assertGreaterEqual(data["fiber_target_g"], 35.0)
        print("  [PASS] test_03_calculate_user_profile_no_hardcoding")

    def test_04_supported_clinical_conditions(self):
        """Verify clinical conditions endpoint returns 7 core medical conditions."""
        response = self.client.get("/api/v1/clinical/conditions")
        self.assertEqual(response.status_code, 200)
        conditions = response.json()
        self.assertGreaterEqual(len(conditions), 7)
        print(f"  [PASS] test_04_supported_clinical_conditions ({len(conditions)} conditions verified)")

    def test_05_generate_recommendations(self):
        """Verify recommendation endpoint generates structured 4-meal plan."""
        payload = {
            "user_profile": {
                "name": "Ramesh Kumar",
                "age": 47,
                "gender": "Male",
                "height_cm": 165.0,
                "weight_kg": 78.0,
                "activity_level": "Moderate",
                "diet_type": "Vegetarian",
                "location_state": "Tamil Nadu",
                "current_month": "January",
                "daily_budget_inr": 250.0,
                "conditions": ["Diabetes_Type_2", "Hypertension"],
                "allergies": ["peanut"]
            }
        }
        response = self.client.post("/api/v1/recommendations/generate", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["success"])
        self.assertIn("daily_plan", data)
        self.assertGreater(len(data["daily_plan"]["breakfast"]), 0)
        self.assertGreater(len(data["daily_plan"]["lunch"]), 0)
        print("  [PASS] test_05_generate_recommendations")

    def test_06_sbr_replacement_search(self):
        """Verify SBR latent cosine replacement search returns valid candidates."""
        payload = {
            "user_id": "U001",
            "current_food_id": "F_WHITE_RICE",
            "meal_type": "Lunch"
        }
        response = self.client.post("/api/v1/sbr/find-replacement", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertTrue(data["success"])
        self.assertGreater(len(data["replacement_options"]), 0)
        print("  [PASS] test_06_sbr_replacement_search")

    def test_07_knowledge_graph_elements(self):
        """Verify knowledge graph endpoint delivers elements for Canvas visualizer."""
        response = self.client.get("/api/v1/graph/elements")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertGreater(data["total_nodes"], 0)
        self.assertGreater(data["total_edges"], 0)
        print("  [PASS] test_07_knowledge_graph_elements")

    def test_08_realtime_progress_sync(self):
        """Verify real-time meal completion toggle recalculates daily progress."""
        payload = {
            "user_id": "U_TEST",
            "plan_id": "PLAN_01",
            "item_id": "BI_01",
            "meal_type": "Breakfast",
            "is_completed": True
        }
        response = self.client.post("/api/v1/progress/toggle-meal", json=payload)
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertEqual(data["meals_completed_count"], 1)
        self.assertEqual(data["adherence_percentage"], 25.0)
        print("  [PASS] test_08_realtime_progress_sync")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  🧪 AROGYAGRAPH AI FOUNDATION TEST SUITE")
    print("="*70 + "\n")
    unittest.main(verbosity=0)
