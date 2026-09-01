"""
API Routes Functional Verification Tests
"""

def test_calculate_profile_endpoint(client):
    """Verifies that user profile calculations compute BMI and targets dynamically without default assumptions."""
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
    response = client.post("/api/v1/users/calculate-profile", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["bmi"] == 28.65
    assert "Obese" in data["bmi_category"]
    assert data["sodium_limit_mg"] <= 1500.0
    assert data["fiber_target_g"] >= 35.0


def test_clinical_conditions_endpoint(client):
    """Verifies retrieval of 7 supported medical conditions."""
    response = client.get("/api/v1/clinical/conditions")
    assert response.status_code == 200
    conditions = response.json()
    assert len(conditions) >= 7
    condition_ids = [c["condition_id"] for c in conditions]
    assert "Diabetes_Type_2" in condition_ids
    assert "Hypertension" in condition_ids
    assert "CKD_Stage_3_4" in condition_ids


def test_generate_recommendation_endpoint(client):
    """Verifies recommendation foundation generates structured 4-meal plan."""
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
    response = client.post("/api/v1/recommendations/generate", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert "daily_plan" in data
    assert len(data["daily_plan"]["breakfast"]) > 0
    assert len(data["daily_plan"]["lunch"]) > 0


def test_sbr_replacement_endpoint(client):
    """Verifies SBR latent cosine replacement search returns valid candidates."""
    payload = {
        "user_id": "U001",
        "current_food_id": "F_WHITE_RICE",
        "meal_type": "Lunch"
    }
    response = client.post("/api/v1/sbr/find-replacement", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert data["success"] is True
    assert len(data["replacement_options"]) > 0
    assert data["replacement_options"][0]["cosine_similarity"] >= 0.85


def test_graph_elements_endpoint(client):
    """Verifies graph endpoint returns nodes and edges for Canvas visualization."""
    response = client.get("/api/v1/graph/elements")
    assert response.status_code == 200
    data = response.json()
    assert data["total_nodes"] > 0
    assert data["total_edges"] > 0
