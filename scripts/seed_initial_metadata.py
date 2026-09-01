"""
Metadata Seeding Script (Clinical conditions, allergies, and nutrients only - ZERO fake user data)
"""

import sys
import os

# Set UTF-8 encoding for standard output on Windows
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

# Add root directory to python path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app.core.database import SessionLocal
from backend.app.models.user import Allergy
from backend.app.models.food import Nutrient


def seed_metadata():
    db = SessionLocal()
    try:
        print("[*] Seeding essential medical reference metadata (zero user data)...")

        # 1. Allergies
        standard_allergies = [
            ("peanut", "Peanuts & Groundnuts", "Legume"),
            ("dairy", "Lactose & Milk Proteins", "Dairy"),
            ("gluten", "Gluten (Wheat, Barley, Rye)", "Cereal"),
            ("soy", "Soy & Soy Derivatives", "Legume"),
            ("tree_nut", "Tree Nuts (Almond, Walnut, Cashew)", "Nut"),
            ("mustard", "Mustard Seeds & Oil", "Seed"),
            ("sesame", "Sesame Seeds (Til)", "Seed"),
            ("egg", "Poultry Eggs", "Animal"),
            ("fish", "Freshwater & Marine Fish", "Seafood"),
            ("shellfish", "Shellfish & Crustaceans", "Seafood"),
        ]

        for alg_id, name, cat in standard_allergies:
            existing = db.query(Allergy).filter(Allergy.allergy_id == alg_id).first()
            if not existing:
                db.add(Allergy(allergy_id=alg_id, name=name, category=cat))

        # 2. Essential Nutrients
        standard_nutrients = [
            ("energy", "Energy (Calories)", "kcal", "Macronutrient"),
            ("protein", "Total Dietary Protein", "g", "Macronutrient"),
            ("carbohydrates", "Available Carbohydrates", "g", "Macronutrient"),
            ("fat", "Total Fat", "g", "Macronutrient"),
            ("fiber", "Total Dietary Fiber", "g", "Macronutrient"),
            ("sugar", "Free / Added Sugars", "g", "Macronutrient"),
            ("sodium", "Sodium (Na)", "mg", "Mineral"),
            ("potassium", "Potassium (K)", "mg", "Mineral"),
            ("phosphorus", "Phosphorus (P)", "mg", "Mineral"),
            ("calcium", "Calcium (Ca)", "mg", "Mineral"),
            ("iron", "Iron (Fe)", "mg", "Mineral"),
        ]

        for nutr_id, name, unit, cat in standard_nutrients:
            existing = db.query(Nutrient).filter(Nutrient.nutrient_id == nutr_id).first()
            if not existing:
                db.add(Nutrient(nutrient_id=nutr_id, name=name, unit=unit, category=cat))

        db.commit()
        print("[+] Master medical metadata (allergies, nutrients) successfully seeded.")
    finally:
        db.close()


if __name__ == "__main__":
    seed_metadata()
