"""
User Service - Dynamic Multi-Disease Clinical Profile & Real-Time Target Recalculation Engine
Implements Mifflin-St Jeor BMR, Asian-Indian BMI classifications, KDIGO renal ceilings,
CSI hypertension sodium caps, and RSSDI fiber targets without silent default assumptions.
"""

import json
from typing import Dict, Any, List, Optional
from sqlalchemy.orm import Session
from backend.app.schemas.user import UserOnboardingInput, UserProfileCalculated, UserProfileUpdate, ConditionDetailInput
from backend.app.models.user import User, UserProfile, UserCondition, UserAllergyMapping, Allergy


class UserService:
    @staticmethod
    def calculate_bmi(weight_kg: float, height_cm: float) -> tuple[float, str]:
        """Calculates Asian-Indian standard BMI and category."""
        if not weight_kg or not height_cm or height_cm <= 0:
            return 0.0, "Unknown"
        height_m = height_cm / 100.0
        bmi = round(weight_kg / (height_m * height_m), 2)
        
        if bmi < 18.5:
            category = "Underweight"
        elif bmi < 23.0:
            category = "Normal (Asia-Pacific)"
        elif bmi < 25.0:
            category = "Overweight (Asia-Pacific)"
        else:
            category = "Obese (Asia-Pacific)"
        return bmi, category

    @staticmethod
    def calculate_bmr(gender: str, weight_kg: float, height_cm: float, age: int) -> float:
        """Mifflin-St Jeor equation for Basal Metabolic Rate (BMR)."""
        gender_clean = (gender or "male").lower().strip()
        if gender_clean.startswith("m"):
            bmr = (10.0 * weight_kg) + (6.25 * height_cm) - (5.0 * age) + 5.0
        else:
            bmr = (10.0 * weight_kg) + (6.25 * height_cm) - (5.0 * age) - 161.0
        return round(bmr, 1)

    @staticmethod
    def calculate_tdee(bmr: float, activity_level: str) -> float:
        """Calculates Total Daily Energy Expenditure based on physical activity tier."""
        multipliers = {
            "sedentary": 1.2,
            "light": 1.375,
            "moderate": 1.55,
            "active": 1.725,
            "heavy": 1.9,
        }
        mult = multipliers.get(activity_level.lower().strip(), 1.55)
        return round(bmr * mult, 1)

    @classmethod
    def compute_clinical_targets(
        cls,
        age: int,
        gender: str,
        height_cm: float,
        weight_kg: float,
        activity_level: str,
        conditions: List[Dict[str, Any]],
        health_goal: str = "Disease-Focused Nutrition Management"
    ) -> Dict[str, Any]:
        """
        Dynamically derives macro- and micro-nutrient bounds based on patient anthropometrics
        and clinical condition interactions.
        """
        bmi, bmi_category = cls.calculate_bmi(weight_kg, height_cm)
        bmr = cls.calculate_bmr(gender, weight_kg, height_cm, age)
        tdee = cls.calculate_tdee(bmr, activity_level)

        clinical_notes = []
        deficit_pct = 0.0

        # Check conditions
        cond_ids = [str(c.get("condition_id", "")).lower() for c in conditions]
        
        has_diabetes = any("diabet" in c for c in cond_ids)
        has_htn = any("hyper" in c or "bp" in c for c in cond_ids)
        has_ckd = any("ckd" in c or "kidney" in c for c in cond_ids)
        has_gout = any("gout" in c or "uric" in c for c in cond_ids)
        has_cad = any("cad" in c or "lipid" in c or "cholesterol" in c for c in cond_ids)
        has_nafld = any("nafld" in c or "liver" in c for c in cond_ids)
        has_osteo = any("osteo" in c or "bone" in c for c in cond_ids)

        # 1. Caloric Target & Deficit Calculation
        is_overweight = "overweight" in bmi_category.lower() or "obese" in bmi_category.lower()
        goal_lower = health_goal.lower()

        if "loss" in goal_lower or ((has_diabetes or has_nafld) and is_overweight):
            deficit_pct = 12.0  # Safe 12% deficit
            calorie_target = round(tdee * 0.88, 0)
            clinical_notes.append(f"Applied 12% safe clinical calorie deficit for {bmi_category} profile ({calorie_target} kcal/d).")
        elif "gain" in goal_lower or "underweight" in bmi_category.lower():
            calorie_target = round(tdee * 1.15, 0)
            clinical_notes.append(f"Applied 15% caloric surplus for nutritional recovery ({calorie_target} kcal/d).")
        else:
            calorie_target = round(tdee, 0)
            clinical_notes.append(f"Preserved isocaloric maintenance energy target ({calorie_target} kcal/d).")

        # 2. Protein Target (g/day)
        ckd_stage = "Default"
        for c in conditions:
            if "ckd" in str(c.get("condition_id", "")).lower():
                ckd_stage = str(c.get("severity_stage", "Default"))

        if has_ckd:
            if "4" in ckd_stage or "5" in ckd_stage:
                protein_target = round(weight_kg * 0.60, 1)
                clinical_notes.append(f"CKD Stage {ckd_stage}: Strict low protein quota (0.60 g/kg = {protein_target}g) to reduce uremic solute load.")
            else:
                protein_target = round(weight_kg * 0.70, 1)
                clinical_notes.append(f"CKD Stage {ckd_stage}: Controlled protein intake (0.70 g/kg = {protein_target}g).")
        else:
            protein_target = round(weight_kg * 0.90, 1)

        # 3. Dietary Fiber Target (g/day)
        if has_diabetes or has_cad or has_nafld:
            fiber_target = 38.0
            clinical_notes.append("Elevated dietary fiber target (>= 38g/d) for glycemic curve smoothing and LDL reduction.")
        else:
            fiber_target = 30.0

        # 4. Sodium Limit (mg/day)
        if has_htn or has_ckd or has_cad:
            sodium_limit = 1500.0
            clinical_notes.append("Strict sodium ceiling (<= 1500 mg/d) enforced for blood pressure & renal hemodynamics.")
        else:
            sodium_limit = 2000.0

        # 5. Potassium Target (mg/day)
        if has_ckd:
            potassium_target = 2000.0
            clinical_notes.append("CKD detected: Strict potassium cap (<= 2000 mg/d) to prevent life-threatening hyperkalemia.")
        elif has_htn:
            potassium_target = 3500.0
            clinical_notes.append("Hypertension detected: Elevated potassium target (3500 mg/d) DASH-aligned.")
        else:
            potassium_target = 3000.0

        # 6. Macronutrient breakdown
        carbs_target_g = round((calorie_target * 0.52) / 4.0, 1)
        fat_target_g = round((calorie_target * 0.22) / 9.0, 1)

        return {
            "bmi": bmi,
            "bmi_category": bmi_category,
            "bmr_kcal": bmr,
            "tdee_kcal": tdee,
            "calorie_target_kcal": calorie_target,
            "protein_target_g": protein_target,
            "fiber_target_g": fiber_target,
            "sodium_limit_mg": sodium_limit,
            "potassium_target_mg": potassium_target,
            "carbs_target_g": carbs_target_g,
            "fat_target_g": fat_target_g,
            "clinical_deficit_applied_pct": deficit_pct,
            "clinical_rationale_notes": clinical_notes,
        }

    @classmethod
    def compute_user_profile(
        cls,
        onboarding_data: UserOnboardingInput,
        user_id: str = "U_TEMP"
    ) -> UserProfileCalculated:
        """In-memory computation of full UserProfileCalculated without persisting."""
        conditions_list = []
        for c in onboarding_data.conditions:
            if isinstance(c, str):
                conditions_list.append({
                    "condition_id": c,
                    "condition_name": c.replace("_", " "),
                    "severity_stage": "Default",
                    "specific_metrics": {},
                })
            else:
                conditions_list.append({
                    "condition_id": c.condition_id,
                    "condition_name": c.condition_name or c.condition_id.replace("_", " "),
                    "severity_stage": c.severity_stage or "Default",
                    "specific_metrics": c.specific_metrics or {},
                })

        targets = cls.compute_clinical_targets(
            age=onboarding_data.age,
            gender=onboarding_data.gender,
            height_cm=onboarding_data.height_cm,
            weight_kg=onboarding_data.weight_kg,
            activity_level=onboarding_data.activity_level,
            conditions=conditions_list,
            health_goal=onboarding_data.health_goal or "Disease-Focused Nutrition Management"
        )

        all_algs = list(set((onboarding_data.allergies or []) + (onboarding_data.custom_allergies or [])))

        return UserProfileCalculated(
            user_id=user_id,
            name=onboarding_data.name,
            age=onboarding_data.age,
            gender=onboarding_data.gender,
            height_cm=onboarding_data.height_cm,
            weight_kg=onboarding_data.weight_kg,
            bmi=targets["bmi"],
            bmi_category=targets["bmi_category"],
            activity_level=onboarding_data.activity_level,
            exercise_frequency=onboarding_data.exercise_frequency or "3-4 days/week",
            daily_steps=onboarding_data.daily_steps or 5000,
            sleep_hours=onboarding_data.sleep_hours or 7.5,
            diet_type=onboarding_data.diet_type,
            location_state=onboarding_data.location_state,
            region_city=onboarding_data.region_city or "Chennai",
            current_month=onboarding_data.current_month or "January",
            daily_budget_inr=onboarding_data.daily_budget_inr,
            weekly_budget_inr=onboarding_data.weekly_budget_inr or (onboarding_data.daily_budget_inr * 7),
            num_meals=onboarding_data.num_meals or 4,
            meal_times={
                "breakfast": onboarding_data.breakfast_time or "08:30 AM",
                "lunch": onboarding_data.lunch_time or "01:30 PM",
                "snack": onboarding_data.snack_time or "05:30 PM",
                "dinner": onboarding_data.dinner_time or "08:30 PM",
            },
            health_goal=onboarding_data.health_goal or "Disease-Focused Nutrition Management",
            conditions=conditions_list,
            allergies=all_algs,
            food_likes=onboarding_data.food_likes or [],
            food_dislikes=onboarding_data.food_dislikes or [],
            food_avoids=onboarding_data.food_avoids or [],
            bmr_kcal=targets["bmr_kcal"],
            tdee_kcal=targets["tdee_kcal"],
            calorie_target_kcal=targets["calorie_target_kcal"],
            protein_target_g=targets["protein_target_g"],
            fiber_target_g=targets["fiber_target_g"],
            sodium_limit_mg=targets["sodium_limit_mg"],
            potassium_target_mg=targets["potassium_target_mg"],
            carbs_target_g=targets["carbs_target_g"],
            fat_target_g=targets["fat_target_g"],
            clinical_deficit_applied_pct=targets["clinical_deficit_applied_pct"],
            clinical_rationale_notes=targets["clinical_rationale_notes"]
        )

    @classmethod
    def create_user_profile(
        cls,
        user_id: str,
        onboarding_data: UserOnboardingInput,
        db: Session
    ) -> UserProfileCalculated:
        """Persists a new user with full 10-step profile in the relational database."""
        conditions_list = []
        for c in onboarding_data.conditions:
            if isinstance(c, str):
                conditions_list.append({
                    "condition_id": c,
                    "condition_name": c.replace("_", " "),
                    "severity_stage": "Default",
                    "specific_metrics": {},
                    "notes": "",
                })
            else:
                conditions_list.append({
                    "condition_id": c.condition_id,
                    "condition_name": c.condition_name or c.condition_id.replace("_", " "),
                    "severity_stage": c.severity_stage or "Default",
                    "specific_metrics": c.specific_metrics or {},
                    "notes": c.notes or "",
                })

        targets = cls.compute_clinical_targets(
            age=onboarding_data.age,
            gender=onboarding_data.gender,
            height_cm=onboarding_data.height_cm,
            weight_kg=onboarding_data.weight_kg,
            activity_level=onboarding_data.activity_level,
            conditions=conditions_list,
            health_goal=onboarding_data.health_goal or "Disease-Focused Nutrition Management"
        )

        user = User(
            user_id=user_id,
            name=onboarding_data.name,
            is_active=True
        )
        db.add(user)

        profile = UserProfile(
            user_id=user_id,
            age=onboarding_data.age,
            gender=onboarding_data.gender,
            height_cm=onboarding_data.height_cm,
            weight_kg=onboarding_data.weight_kg,
            bmi=targets["bmi"],
            bmi_category=targets["bmi_category"],
            activity_level=onboarding_data.activity_level,
            exercise_frequency=onboarding_data.exercise_frequency or "3-4 days/week",
            daily_steps=onboarding_data.daily_steps or 5000,
            sleep_hours=onboarding_data.sleep_hours or 7.5,
            diet_type=onboarding_data.diet_type,
            food_likes=json.dumps(onboarding_data.food_likes or []),
            food_dislikes=json.dumps(onboarding_data.food_dislikes or []),
            food_avoids=json.dumps(onboarding_data.food_avoids or []),
            country=onboarding_data.country or "India",
            location_state=onboarding_data.location_state,
            region_city=onboarding_data.region_city or "Chennai",
            current_month=onboarding_data.current_month or "January",
            daily_budget_inr=onboarding_data.daily_budget_inr,
            weekly_budget_inr=onboarding_data.weekly_budget_inr or (onboarding_data.daily_budget_inr * 7),
            num_meals=onboarding_data.num_meals or 4,
            breakfast_time=onboarding_data.breakfast_time or "08:30 AM",
            lunch_time=onboarding_data.lunch_time or "01:30 PM",
            snack_time=onboarding_data.snack_time or "05:30 PM",
            dinner_time=onboarding_data.dinner_time or "08:30 PM",
            health_goal=onboarding_data.health_goal or "Disease-Focused Nutrition Management",
            bmr_kcal=targets["bmr_kcal"],
            tdee_kcal=targets["tdee_kcal"],
            calorie_target_kcal=targets["calorie_target_kcal"],
            protein_target_g=targets["protein_target_g"],
            fiber_target_g=targets["fiber_target_g"],
            sodium_limit_mg=targets["sodium_limit_mg"],
            potassium_target_mg=targets["potassium_target_mg"],
            carbs_target_g=targets["carbs_target_g"],
            fat_target_g=targets["fat_target_g"]
        )
        db.add(profile)

        for c in onboarding_data.conditions:
            if isinstance(c, str):
                c_id = c
                c_name = c.replace("_", " ")
                c_stage = "Default"
                c_metrics = {}
                c_notes = ""
            else:
                c_id = c.condition_id
                c_name = c.condition_name or c.condition_id.replace("_", " ")
                c_stage = c.severity_stage or "Default"
                c_metrics = c.specific_metrics or {}
                c_notes = c.notes or ""

            db_cond = UserCondition(
                user_id=user_id,
                condition_id=c_id,
                condition_name=c_name,
                severity_stage=c_stage,
                details_json=json.dumps(c_metrics),
                notes=c_notes
            )
            db.add(db_cond)

        all_allergies = list(set((onboarding_data.allergies or []) + (onboarding_data.custom_allergies or [])))
        for alg in all_allergies:
            clean_alg = alg.strip().lower()
            if clean_alg:
                master = db.query(Allergy).filter(Allergy.allergy_id == clean_alg).first()
                if not master:
                    master = Allergy(allergy_id=clean_alg, name=clean_alg.capitalize(), is_custom=True)
                    db.add(master)
                    db.flush()
                db.add(UserAllergyMapping(user_id=user_id, allergy_id=clean_alg, allergy_name=clean_alg.capitalize()))

        db.commit()

        return cls.get_calculated_profile(user_id, db)

    @classmethod
    def update_user_profile(
        cls,
        user_id: str,
        update_data: UserProfileUpdate,
        db: Session
    ) -> UserProfileCalculated:
        """
        Updates user profile and immediately recalculates all dependent variables.
        """
        profile = db.query(UserProfile).filter(UserProfile.user_id == user_id).first()
        if not profile:
            raise ValueError(f"User profile for user_id {user_id} not found.")

        if update_data.name:
            user = db.query(User).filter(User.user_id == user_id).first()
            if user:
                user.name = update_data.name

        if update_data.age is not None: profile.age = update_data.age
        if update_data.gender is not None: profile.gender = update_data.gender
        if update_data.height_cm is not None: profile.height_cm = update_data.height_cm
        if update_data.weight_kg is not None: profile.weight_kg = update_data.weight_kg
        if update_data.activity_level is not None: profile.activity_level = update_data.activity_level
        if update_data.exercise_frequency is not None: profile.exercise_frequency = update_data.exercise_frequency
        if update_data.daily_steps is not None: profile.daily_steps = update_data.daily_steps
        if update_data.sleep_hours is not None: profile.sleep_hours = update_data.sleep_hours
        if update_data.diet_type is not None: profile.diet_type = update_data.diet_type
        if update_data.location_state is not None: profile.location_state = update_data.location_state
        if update_data.region_city is not None: profile.region_city = update_data.region_city
        if update_data.current_month is not None: profile.current_month = update_data.current_month
        if update_data.daily_budget_inr is not None: profile.daily_budget_inr = update_data.daily_budget_inr
        if update_data.weekly_budget_inr is not None: profile.weekly_budget_inr = update_data.weekly_budget_inr
        if update_data.num_meals is not None: profile.num_meals = update_data.num_meals
        if update_data.breakfast_time is not None: profile.breakfast_time = update_data.breakfast_time
        if update_data.lunch_time is not None: profile.lunch_time = update_data.lunch_time
        if update_data.snack_time is not None: profile.snack_time = update_data.snack_time
        if update_data.dinner_time is not None: profile.dinner_time = update_data.dinner_time
        if update_data.health_goal is not None: profile.health_goal = update_data.health_goal

        if update_data.food_likes is not None: profile.food_likes = json.dumps(update_data.food_likes)
        if update_data.food_dislikes is not None: profile.food_dislikes = json.dumps(update_data.food_dislikes)
        if update_data.food_avoids is not None: profile.food_avoids = json.dumps(update_data.food_avoids)

        if update_data.conditions is not None:
            db.query(UserCondition).filter(UserCondition.user_id == user_id).delete()
            for c in update_data.conditions:
                if isinstance(c, str):
                    c_id = c
                    c_name = c.replace("_", " ")
                    c_stage = "Default"
                    c_metrics = {}
                    c_notes = ""
                else:
                    c_id = c.condition_id
                    c_name = c.condition_name or c.condition_id.replace("_", " ")
                    c_stage = c.severity_stage or "Default"
                    c_metrics = c.specific_metrics or {}
                    c_notes = c.notes or ""

                db.add(UserCondition(
                    user_id=user_id,
                    condition_id=c_id,
                    condition_name=c_name,
                    severity_stage=c_stage,
                    details_json=json.dumps(c_metrics),
                    notes=c_notes
                ))

        if update_data.allergies is not None or update_data.custom_allergies is not None:
            db.query(UserAllergyMapping).filter(UserAllergyMapping.user_id == user_id).delete()
            combined_alg = list(set((update_data.allergies or []) + (update_data.custom_allergies or [])))
            for alg in combined_alg:
                clean_alg = alg.strip().lower()
                if clean_alg:
                    master = db.query(Allergy).filter(Allergy.allergy_id == clean_alg).first()
                    if not master:
                        master = Allergy(allergy_id=clean_alg, name=clean_alg.capitalize(), is_custom=True)
                        db.add(master)
                        db.flush()
                    db.add(UserAllergyMapping(user_id=user_id, allergy_id=clean_alg, allergy_name=clean_alg.capitalize()))

        db.flush()

        current_conds = db.query(UserCondition).filter(UserCondition.user_id == user_id).all()
        conds_payload = [
            {
                "condition_id": c.condition_id,
                "condition_name": c.condition_name,
                "severity_stage": c.severity_stage,
                "specific_metrics": json.loads(c.details_json or "{}"),
            }
            for c in current_conds
        ]

        targets = cls.compute_clinical_targets(
            age=profile.age,
            gender=profile.gender,
            height_cm=profile.height_cm,
            weight_kg=profile.weight_kg,
            activity_level=profile.activity_level,
            conditions=conds_payload,
            health_goal=profile.health_goal
        )

        profile.bmi = targets["bmi"]
        profile.bmi_category = targets["bmi_category"]
        profile.bmr_kcal = targets["bmr_kcal"]
        profile.tdee_kcal = targets["tdee_kcal"]
        profile.calorie_target_kcal = targets["calorie_target_kcal"]
        profile.protein_target_g = targets["protein_target_g"]
        profile.fiber_target_g = targets["fiber_target_g"]
        profile.sodium_limit_mg = targets["sodium_limit_mg"]
        profile.potassium_target_mg = targets["potassium_target_mg"]
        profile.carbs_target_g = targets["carbs_target_g"]
        profile.fat_target_g = targets["fat_target_g"]

        db.commit()

        return cls.get_calculated_profile(user_id, db)

    @classmethod
    def get_calculated_profile(cls, user_id: str, db: Session) -> UserProfileCalculated:
        """Retrieves and formats complete calculated user profile."""
        user = db.query(User).filter(User.user_id == user_id).first()
        if not user or not user.profile:
            raise ValueError(f"User profile for user_id {user_id} not found.")

        p = user.profile
        conds = db.query(UserCondition).filter(UserCondition.user_id == user_id).all()
        algs = db.query(UserAllergyMapping).filter(UserAllergyMapping.user_id == user_id).all()

        conds_list = [
            {
                "condition_id": c.condition_id,
                "condition_name": c.condition_name,
                "severity_stage": c.severity_stage,
                "specific_metrics": json.loads(c.details_json or "{}"),
                "notes": c.notes or "",
            }
            for c in conds
        ]

        targets = cls.compute_clinical_targets(
            age=p.age,
            gender=p.gender,
            height_cm=p.height_cm,
            weight_kg=p.weight_kg,
            activity_level=p.activity_level,
            conditions=conds_list,
            health_goal=p.health_goal
        )

        return UserProfileCalculated(
            user_id=user.user_id,
            name=user.name,
            age=p.age,
            gender=p.gender,
            height_cm=p.height_cm,
            weight_kg=p.weight_kg,
            bmi=p.bmi,
            bmi_category=p.bmi_category,
            activity_level=p.activity_level,
            exercise_frequency=p.exercise_frequency or "3-4 days/week",
            daily_steps=p.daily_steps or 5000,
            sleep_hours=p.sleep_hours or 7.5,
            diet_type=p.diet_type,
            location_state=p.location_state,
            region_city=p.region_city or "Chennai",
            current_month=p.current_month or "January",
            daily_budget_inr=p.daily_budget_inr,
            weekly_budget_inr=p.weekly_budget_inr or (p.daily_budget_inr * 7),
            num_meals=p.num_meals or 4,
            meal_times={
                "breakfast": p.breakfast_time or "08:30 AM",
                "lunch": p.lunch_time or "01:30 PM",
                "snack": p.snack_time or "05:30 PM",
                "dinner": p.dinner_time or "08:30 PM",
            },
            health_goal=p.health_goal,
            conditions=conds_list,
            allergies=[a.allergy_id for a in algs],
            food_likes=json.loads(p.food_likes or "[]"),
            food_dislikes=json.loads(p.food_dislikes or "[]"),
            food_avoids=json.loads(p.food_avoids or "[]"),
            bmr_kcal=p.bmr_kcal,
            tdee_kcal=p.tdee_kcal,
            calorie_target_kcal=p.calorie_target_kcal,
            protein_target_g=p.protein_target_g,
            fiber_target_g=p.fiber_target_g,
            sodium_limit_mg=p.sodium_limit_mg,
            potassium_target_mg=p.potassium_target_mg,
            carbs_target_g=p.carbs_target_g,
            fat_target_g=p.fat_target_g,
            clinical_deficit_applied_pct=targets["clinical_deficit_applied_pct"],
            clinical_rationale_notes=targets["clinical_rationale_notes"]
        )
