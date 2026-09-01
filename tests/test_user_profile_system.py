"""
Comprehensive User Profile & Onboarding System Tests
Tests:
1. Complete 10-step user onboarding & persistence
2. Incomplete profile validation
3. Invalid value bounds validation
4. Multiple disease profiles & conditional clinical limits
5. Standard and custom allergy exclusions
6. Profile editing via PATCH without page reload
7. Real-time dependent recalculation cascades (Weight -> BMI -> BMR -> TDEE -> Calorie target -> Protein -> Sodium -> Potassium)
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
from backend.app.models.user import User, UserProfile, UserCondition, UserAllergyMapping


class TestUserProfileSystem(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        Base.metadata.create_all(bind=engine)
        cls.client = TestClient(app)

    def test_01_complete_10step_onboarding(self):
        """Test successful creation and persistence of complete 10-step user profile."""
        payload = {
            "name": "Arunachalam Murugan",
            "age": 47,
            "gender": "Male",
            "height_cm": 165.0,
            "weight_kg": 78.0,
            "activity_level": "Moderate",
            "exercise_frequency": "4 days/week",
            "daily_steps": 7000,
            "sleep_hours": 7.5,
            "conditions": [
                {
                    "condition_id": "Diabetes_Type_2",
                    "condition_name": "Type 2 Diabetes",
                    "specific_metrics": {"hba1c": 7.4}
                },
                {
                    "condition_id": "Hypertension",
                    "condition_name": "Essential Hypertension",
                    "specific_metrics": {"blood_pressure": "138/88"}
                }
            ],
            "allergies": ["peanut"],
            "custom_allergies": ["Brinjal (Eggplant)"],
            "diet_type": "Vegetarian",
            "food_likes": ["Oats Idli", "Moong Dal", "Bitter Gourd"],
            "food_dislikes": ["Ridge Gourd"],
            "food_avoids": ["Refined Sugar"],
            "country": "India",
            "location_state": "Tamil Nadu",
            "region_city": "Chennai",
            "current_month": "January",
            "daily_budget_inr": 250.0,
            "weekly_budget_inr": 1750.0,
            "num_meals": 4,
            "breakfast_time": "08:30 AM",
            "lunch_time": "01:30 PM",
            "snack_time": "05:30 PM",
            "dinner_time": "08:30 PM",
            "health_goal": "Disease-Focused Nutrition Management"
        }

        response = self.client.post("/api/v1/users/onboarding", json=payload)
        self.assertEqual(response.status_code, 201)
        data = response.json()

        self.assertIn("user_id", data)
        self.assertEqual(data["name"], "Arunachalam Murugan")
        self.assertEqual(data["bmi"], 28.65)
        self.assertEqual(data["bmi_category"], "Obese (Asia-Pacific)")
        self.assertEqual(data["bmr_kcal"], 1581.2)
        self.assertEqual(data["tdee_kcal"], 2450.9)
        self.assertEqual(data["calorie_target_kcal"], 2157.0)  # 12% clinical deficit applied
        self.assertEqual(data["fiber_target_g"], 38.0)
        self.assertEqual(data["sodium_limit_mg"], 1500.0)
        self.assertEqual(data["potassium_target_mg"], 3500.0)
        self.assertIn("peanut", data["allergies"])
        self.assertIn("brinjal (eggplant)", data["allergies"])
        print("  [PASS] test_01_complete_10step_onboarding")

    def test_02_incomplete_profile_validation(self):
        """Test rejection when required onboarding parameters are missing."""
        # Missing weight_kg and height_cm
        incomplete_payload = {
            "name": "Incomplete User",
            "age": 30,
            "gender": "Male",
            "activity_level": "Moderate",
            "diet_type": "Vegetarian",
            "location_state": "Tamil Nadu",
            "daily_budget_inr": 200.0
        }
        response = self.client.post("/api/v1/users/onboarding", json=incomplete_payload)
        self.assertEqual(response.status_code, 422)
        print("  [PASS] test_02_incomplete_profile_validation (HTTP 422 caught missing fields)")

    def test_03_invalid_value_bounds(self):
        """Test rejection of physiologically impossible or out-of-bound values."""
        # Age = 150 (out of bounds), weight = -50 (negative)
        invalid_payload = {
            "name": "Invalid User",
            "age": 150,
            "gender": "Alien",
            "height_cm": 165.0,
            "weight_kg": -50.0,
            "activity_level": "Moderate",
            "diet_type": "Vegetarian",
            "location_state": "Tamil Nadu",
            "daily_budget_inr": 250.0
        }
        response = self.client.post("/api/v1/users/onboarding", json=invalid_payload)
        self.assertEqual(response.status_code, 422)
        print("  [PASS] test_03_invalid_value_bounds (HTTP 422 rejected invalid values)")

    def test_04_multiple_diseases_ckd_stage_caps(self):
        """Test clinical constraint adjustments for multi-morbid CKD Stage 4 + Hypertension."""
        payload = {
            "name": "Kalyani Ammal",
            "age": 62,
            "gender": "Female",
            "height_cm": 152.0,
            "weight_kg": 56.0,
            "activity_level": "Sedentary",
            "conditions": [
                {
                    "condition_id": "CKD",
                    "condition_name": "Chronic Kidney Disease",
                    "severity_stage": "Stage 4",
                    "specific_metrics": {"gfr": 22}
                },
                {
                    "condition_id": "Hypertension",
                    "condition_name": "Hypertension"
                }
            ],
            "diet_type": "Vegetarian",
            "location_state": "Karnataka",
            "daily_budget_inr": 200.0,
            "health_goal": "Renal Protection (CKD Care)"
        }

        response = self.client.post("/api/v1/users/onboarding", json=payload)
        self.assertEqual(response.status_code, 201)
        data = response.json()

        # In CKD Stage 4: strict protein limit 0.60 g/kg (56 * 0.6 = 33.6g)
        self.assertEqual(data["protein_target_g"], 33.6)
        # Potassium strictly capped at 2000mg despite hypertension
        self.assertEqual(data["potassium_target_mg"], 2000.0)
        # Sodium strictly capped at 1500mg
        self.assertEqual(data["sodium_limit_mg"], 1500.0)
        print("  [PASS] test_04_multiple_diseases_ckd_stage_caps (Renal protections verified)")

    def test_05_profile_editing_and_dependent_recalculation(self):
        """Test editing weight dynamically triggers cascade recalculation of BMI, BMR, TDEE, Calorie deficit."""
        # 1. Create User
        payload = {
            "name": "Suresh Patel",
            "age": 45,
            "gender": "Male",
            "height_cm": 170.0,
            "weight_kg": 85.0,  # Obese initial weight
            "activity_level": "Moderate",
            "conditions": [{"condition_id": "Diabetes_Type_2"}],
            "diet_type": "Vegetarian",
            "location_state": "Gujarat",
            "daily_budget_inr": 300.0
        }
        res = self.client.post("/api/v1/users/onboarding", json=payload)
        self.assertEqual(res.status_code, 201)
        user_id = res.json()["user_id"]
        initial_bmi = res.json()["bmi"]
        initial_cal = res.json()["calorie_target_kcal"]
        self.assertEqual(initial_bmi, 29.41)

        # 2. User loses weight to 70kg (Normal weight range)
        patch_payload = {
            "weight_kg": 70.0
        }
        res_patch = self.client.patch(f"/api/v1/users/{user_id}", json=patch_payload)
        self.assertEqual(res_patch.status_code, 200)
        updated = res_patch.json()

        # 3. Verify dependent values updated immediately
        self.assertEqual(updated["weight_kg"], 70.0)
        self.assertEqual(updated["bmi"], 24.22)  # 70 / (1.7^2) = 24.22
        self.assertNotEqual(updated["bmi"], initial_bmi)
        self.assertLess(updated["bmr_kcal"], res.json()["bmr_kcal"])
        self.assertLess(updated["calorie_target_kcal"], initial_cal)
        print(f"  [PASS] test_05_profile_editing_and_dependent_recalculation (BMI {initial_bmi} -> {updated['bmi']})")


if __name__ == "__main__":
    print("\n" + "="*70)
    print("  🧪 AROGYAGRAPH AI USER PROFILE & DATABASE TEST SUITE")
    print("="*70 + "\n")
    unittest.main(verbosity=0)
