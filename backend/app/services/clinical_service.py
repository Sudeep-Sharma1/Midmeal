"""
Clinical Service - Multi-Disease Guideline & Rule Engine
Manages clinical rules from RSSDI, CSI, KDIGO, LAI, and ICMR.
"""

from typing import List, Dict, Any
from backend.app.schemas.clinical import ConditionDetail


class ClinicalService:
    @staticmethod
    def get_supported_conditions() -> List[ConditionDetail]:
        """Returns the 7 core chronic conditions supported by ArogyaGraph AI."""
        return [
            ConditionDetail(
                condition_id="Diabetes_Type_2",
                name="Type 2 Diabetes Mellitus",
                description="Chronic endocrine condition requiring strict glycemic load control and elevated dietary fiber.",
                guideline_source="RSSDI / ICMR Guidelines",
                key_nutrient_targets=["Fiber >= 35g", "Free Sugars <= 5%", "Low GI Carbohydrates"],
                restricted_foods_summary=["Maida", "White Sugar", "Jaggery excess", "High-GI polished white rice"],
                beneficial_foods_summary=["Barnyard Millet", "Foxtail Millet", "Bitter Gourd", "Fenugreek seeds", "Yellow Moong Dal"]
            ),
            ConditionDetail(
                condition_id="Hypertension",
                name="Essential Hypertension",
                description="Elevated blood pressure requiring strict sodium limitation and adequate potassium support.",
                guideline_source="Cardiological Society of India (CSI) / WHO Guidelines",
                key_nutrient_targets=["Sodium <= 1500mg", "Potassium >= 3500mg", "DASH-compliant micronutrients"],
                restricted_foods_summary=["Achar (Pickles)", "Papads", "Salted Butter/Snacks", "Processed Sauces"],
                beneficial_foods_summary=["Murungai Keerai (Moringa)", "Amla", "Garlic", "Bottle Gourd (Lauki)", "Flaxseeds"]
            ),
            ConditionDetail(
                condition_id="CKD_Stage_3_4",
                name="Chronic Kidney Disease (Stages 3–4)",
                description="Impaired renal clearance requiring strict protein limitation, sodium cap, and strict potassium/phosphorus restrictions.",
                guideline_source="KDIGO Clinical Practice Guidelines",
                key_nutrient_targets=["Protein 0.6-0.8 g/kg", "Sodium <= 1500mg", "Potassium <= 2000mg", "Phosphorus <= 800mg"],
                restricted_foods_summary=["High-potassium fruits (Banana, Coconut water)", "Whole pulses in excess", "High phosphorus dairy"],
                beneficial_foods_summary=["Steamed Ridge Gourd", "Bottle Gourd", "Sago", "Controlled white rice"]
            ),
            ConditionDetail(
                condition_id="Hyperuricemia_Gout",
                name="Hyperuricemia & Gout",
                description="Elevated uric acid causing crystal arthropathy; requires strict purine restriction and urine alkalinization.",
                guideline_source="ICMR Purine Protocols",
                key_nutrient_targets=["Strict Low-Purine", "High Hydration", "Alkaline Ash Diet"],
                restricted_foods_summary=["Red Meat", "Seafood", "Red Masoor Dal in excess", "Beer/Yeast extracts"],
                beneficial_foods_summary=["Low-fat Curd/Yogurt", "Cherries", "Lemon water", "Cucumber", "Oats"]
            ),
            ConditionDetail(
                condition_id="CAD_Dyslipidemia",
                name="CAD & Dyslipidemia",
                description="Atherosclerotic cardiovascular risk; requires saturated fat minimization and soluble fiber optimization.",
                guideline_source="Lipid Association of India (LAI)",
                key_nutrient_targets=["Saturated Fat <= 7%", "Zero Trans Fats", "Soluble Fiber >= 15g"],
                restricted_foods_summary=["Vanaspati / Dalda", "Excess Ghee", "Deep-fried snacks", "Commercial bakery goods"],
                beneficial_foods_summary=["Oats", "Walnuts", "Mustard Oil", "Sprouted Moong", "Fenugreek"]
            ),
            ConditionDetail(
                condition_id="NAFLD",
                name="Non-Alcoholic Fatty Liver Disease",
                description="Hepatic steatosis requiring reduction of high-fructose syrups, refined carbohydrates, and inclusion of antioxidant-rich foods.",
                guideline_source="Indian National Association for Study of the Liver (INASL)",
                key_nutrient_targets=["Low GI Carbs", "Choline & Antioxidants", "Avoid Added Fructose"],
                restricted_foods_summary=["High Fructose Corn Syrup", "Sweetened Sodas", "Fried farsan", "Refined flour"],
                beneficial_foods_summary=["Green Tea", "Turmeric", "Moringa leaves", "Sprouted legumes", "Black coffee"]
            ),
            ConditionDetail(
                condition_id="Osteoporosis",
                name="Osteoporosis & Osteopenia",
                description="Bone mineral density loss; requires optimal calcium, vitamin D synergists, and balanced phosphorus.",
                guideline_source="Indian Society for Bone and Mineral Research (ISBMR)",
                key_nutrient_targets=["Calcium >= 1000-1200mg", "Phosphorus-to-Calcium ratio ~ 1:1"],
                restricted_foods_summary=["Excessive Sodium", "Excess Caffeine", "Carbonated Soft Drinks"],
                beneficial_foods_summary=["Ragi (Finger Millet)", "Sesame Seeds (Til)", "Curd", "Paneer", "Moringa Leaves"]
            ),
        ]
