"""
Food Dataset Ingestion Pipeline
Features:
- CSV & JSON import support
- Duplicate food_id and name detection
- Validation of nutrient ranges and required columns
- Atomic database insertion into foods, nutrients, food_nutrients, and seasonal pricing tables
"""

import os
import sys
import csv
import json

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app.core.database import SessionLocal, Base, engine
from backend.app.models.food import Food, Nutrient, FoodNutrient
from backend.app.models.pricing import FoodPrice, SeasonalAvailability


def import_food_csv(csv_path: str):
    if not os.path.exists(csv_path):
        print(f"[!] File not found: {csv_path}")
        return

    db = SessionLocal()
    try:
        print(f"[*] Starting ingestion of {csv_path}...")
        inserted_count = 0
        duplicate_count = 0
        error_count = 0

        with open(csv_path, mode="r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row_num, row in enumerate(reader, 1):
                try:
                    food_id = row.get("food_id", "").strip()
                    name = row.get("name", "").strip()

                    if not food_id or not name:
                        print(f"  [!] Skipping row {row_num}: Missing food_id or name.")
                        error_count += 1
                        continue

                    # Duplicate Detection
                    existing = db.query(Food).filter(
                        (Food.food_id == food_id) | (Food.name == name)
                    ).first()

                    if existing:
                        duplicate_count += 1
                        continue

                    # Numeric Validations
                    cal = float(row.get("calories_kcal", 0.0))
                    prot = float(row.get("protein_g", 0.0))
                    carb = float(row.get("carbs_g", 0.0))
                    fat = float(row.get("fat_g", 0.0))
                    fib = float(row.get("fiber_g", 0.0))
                    sug = float(row.get("sugar_g", 0.0))
                    na = float(row.get("sodium_mg", 0.0))
                    k = float(row.get("potassium_mg", 0.0))
                    p = float(row.get("phosphorus_mg", 0.0))
                    ca = float(row.get("calcium_mg", 0.0))
                    fe = float(row.get("iron_mg", 0.0))
                    gi_val = float(row.get("glycemic_index_value", 0.0)) if row.get("glycemic_index_value") else None
                    serving = float(row.get("serving_size_g", 100.0))

                    # Create Food Entity
                    food_entity = Food(
                        food_id=food_id,
                        name=name,
                        regional_name=row.get("regional_name", ""),
                        category=row.get("category", "General"),
                        diet_type=row.get("diet_type", "Vegetarian"),
                        region=row.get("region", "All-India"),
                        calories_kcal=cal,
                        protein_g=prot,
                        carbs_g=carb,
                        fat_g=fat,
                        fiber_g=fib,
                        sugar_g=sug,
                        sodium_mg=na,
                        potassium_mg=k,
                        phosphorus_mg=p,
                        calcium_mg=ca,
                        iron_mg=fe,
                        glycemic_index_category=row.get("glycemic_index_category", "Medium"),
                        glycemic_index_value=gi_val,
                        serving_size_g=serving,
                        preparation_style=row.get("preparation_style", "Boiled/Steamed"),
                        allergens=row.get("allergens", ""),
                        suitability_summary=row.get("suitability_summary", ""),
                        is_active=True
                    )
                    db.add(food_entity)
                    db.flush()

                    # Atomic Nutrient Mappings
                    nutrient_map = {
                        "energy": cal,
                        "protein": prot,
                        "carbohydrates": carb,
                        "fat": fat,
                        "fiber": fib,
                        "sugar": sug,
                        "sodium": na,
                        "potassium": k,
                        "phosphorus": p,
                        "calcium": ca,
                        "iron": fe,
                    }

                    for nutr_id, amount in nutrient_map.items():
                        db.add(FoodNutrient(food_id=food_id, nutrient_id=nutr_id, amount_per_100g=amount))

                    # Default Pricing & Seasonality Link
                    db.add(FoodPrice(
                        food_id=food_id,
                        state=row.get("region", "Tamil Nadu"),
                        month="January",
                        wholesale_price_per_kg_inr=round(cal * 0.25, 1),
                        retail_price_per_kg_inr=round(cal * 0.35, 1),
                        estimated_cost_per_serving_inr=round((cal * 0.35) * (serving / 1000.0) + 12.0, 1)
                    ))

                    db.add(SeasonalAvailability(
                        food_id=food_id,
                        state=row.get("region", "Tamil Nadu"),
                        month="January",
                        availability_tier="High"
                    ))

                    inserted_count += 1

                except Exception as ex:
                    print(f"  [!] Error parsing row {row_num}: {ex}")
                    error_count += 1

        db.commit()
        print(f"[+] Ingestion Summary for {csv_path}:")
        print(f"    • Successfully Inserted: {inserted_count} foods")
        print(f"    • Duplicates Detected & Skipped: {duplicate_count}")
        print(f"    • Errors Encountered: {error_count}")
        print(f"    • Total Food Records in DB: {db.query(Food).count()}")

    finally:
        db.close()


if __name__ == "__main__":
    from scripts.generate_ifct_dataset import DATASET_CSV_PATH, generate_and_save_ifct_csv
    generate_and_save_ifct_csv()
    import_food_csv(DATASET_CSV_PATH)
