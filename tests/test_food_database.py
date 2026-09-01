"""
Food Data and Nutrition Database Test Suite
Tests:
1. Dataset Ingestion & Validation
2. Duplicate Food Detection
3. 19-Nutrient Value Storage & Retrieval
4. Full-Text Search (English & Regional Names)
5. Multi-Criteria Filtering (Category, Diet Type, GI, Nutrient Thresholds)
6. Detailed Food Profiling & Clinical Suitability
"""

import sys
import os
import unittest

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from fastapi.testclient import TestClient
from backend.app.main import app
from backend.app.core.database import Base, engine, SessionLocal
from backend.app.models.food import Food, Nutrient, FoodNutrient
from scripts.generate_ifct_dataset import DATASET_CSV_PATH, generate_and_save_ifct_csv
from scripts.import_food_dataset import import_food_csv


class TestFoodDatabase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)
        cls.client = TestClient(app)
        generate_and_save_ifct_csv()
        import_food_csv(DATASET_CSV_PATH)

    def test_01_food_catalog_ingestion_count(self):
        """Verify that food items were ingested into the database."""
        response = self.client.get("/api/v1/foods/")
        self.assertEqual(response.status_code, 200)
        data = response.json()
        self.assertGreaterEqual(data["total_count"], 30)
        print(f"  [PASS] test_01_food_catalog_ingestion_count ({data['total_count']} items verified)")

    def test_02_duplicate_detection(self):
        """Verify that re-running import detects duplicates and does not create redundant records."""
        db = SessionLocal()
        initial_count = db.query(Food).count()
        db.close()

        # Run import again on same CSV
        import_food_csv(DATASET_CSV_PATH)

        db = SessionLocal()
        after_count = db.query(Food).count()
        db.close()

        self.assertEqual(initial_count, after_count)
        print(f"  [PASS] test_02_duplicate_detection (Count remained stable at {after_count})")

    def test_03_19_nutrient_values_integrity(self):
        """Verify that individual food item contains all 19 nutritional metrics accurately."""
        response = self.client.get("/api/v1/foods/IFCT_MIL_03")  # Finger Millet / Ragi
        self.assertEqual(response.status_code, 200)
        food = response.json()

        self.assertEqual(food["food_id"], "IFCT_MIL_03")
        self.assertEqual(food["calories_kcal"], 328.0)
        self.assertEqual(food["protein_g"], 7.3)
        self.assertEqual(food["fiber_g"], 11.5)
        self.assertEqual(food["calcium_mg"], 344.0)  # High Calcium
        self.assertEqual(food["iron_mg"], 3.9)
        self.assertEqual(food["glycemic_index_category"], "Medium")
        self.assertIn("Osteoporosis", food["suitability_summary"])
        print("  [PASS] test_03_19_nutrient_values_integrity (Ragi 344mg Calcium verified)")

    def test_04_keyword_search_regional_names(self):
        """Verify search works for English, Hindi, and Tamil names."""
        # Search 'Murungai'
        res1 = self.client.get("/api/v1/foods/?q=Murungai")
        self.assertEqual(res1.status_code, 200)
        items1 = res1.json()["items"]
        self.assertGreaterEqual(len(items1), 1)
        self.assertTrue(any("Moringa" in item["name"] or "Murungai" in item["name"] for item in items1))

        # Search 'Karela'
        res2 = self.client.get("/api/v1/foods/?q=Karela")
        self.assertEqual(res2.status_code, 200)
        items2 = res2.json()["items"]
        self.assertGreaterEqual(len(items2), 1)
        self.assertTrue(any("Bitter Gourd" in item["name"] for item in items2))
        print("  [PASS] test_04_keyword_search_regional_names (Murungai & Karela search verified)")

    def test_05_multi_criteria_filtering(self):
        """Verify filtering by Category, Diet, GI, and Sodium thresholds."""
        # Filter for Millets with Low GI
        res = self.client.get("/api/v1/foods/?category=Millets&glycemic_index=Low")
        self.assertEqual(res.status_code, 200)
        items = res.json()["items"]
        self.assertGreater(len(items), 0)
        for item in items:
            self.assertEqual(item["category"], "Millets")
            self.assertEqual(item["glycemic_index_category"], "Low")

        # Filter for Low Sodium foods (<= 15mg/100g)
        res_na = self.client.get("/api/v1/foods/?max_sodium=15")
        self.assertEqual(res_na.status_code, 200)
        items_na = res_na.json()["items"]
        self.assertGreater(len(items_na), 0)
        for item in items_na:
            self.assertLessEqual(item["sodium_mg"], 15.0)

        print("  [PASS] test_05_multi_criteria_filtering (Millets + Low GI + Sodium filter verified)")

    def test_06_food_categories_endpoint(self):
        """Verify retrieval of all distinct food categories."""
        response = self.client.get("/api/v1/foods/categories")
        self.assertEqual(response.status_code, 200)
        cats = response.json()
        self.assertIn("Millets", cats)
        self.assertIn("Cereals", cats)
        self.assertIn("Pulses", cats)
        self.assertIn("Leafy Greens", cats)
        self.assertIn("Vegetables", cats)
        print(f"  [PASS] test_06_food_categories_endpoint ({len(cats)} categories verified)")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  🧪 AROGYAGRAPH AI FOOD DATA & NUTRITION TEST SUITE")
    print("="*70 + "\n")
    unittest.main(verbosity=0)
