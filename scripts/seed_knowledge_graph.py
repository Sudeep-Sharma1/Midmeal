"""
Clinical Knowledge Graph Seeder
Seeds:
- 8 Disease entities with full metadata
- DiseaseNutrientRule triplets (Disease → RESTRICTS/RECOMMENDS → Nutrient)
- DiseaseFoodRule triplets (Disease → AVOIDS/SUITABLE_FOR → Food)
- KnowledgeGraphNode entries for all entity types
- KnowledgeGraphEdge entries for all 9 relationship types

All rules are derived from:
- RSSDI (Diabetes)   - KDIGO (CKD)       - CSI (Hypertension)
- LAI (Dyslipidemia) - ISBMR (Bone)       - INASL (Liver)
- ICMR Purine Tables (Gout)
"""

import os
import sys
import json

if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except AttributeError:
        pass

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from backend.app.core.database import SessionLocal, engine, Base
from backend.app.models.clinical import Disease, DiseaseNutrientRule, DiseaseFoodRule
from backend.app.models.graph import KnowledgeGraphNode, KnowledgeGraphEdge


# ─────────────────────────────────────────────
# DISEASE ENTITY DEFINITIONS
# ─────────────────────────────────────────────
DISEASE_ENTITIES = [
    {
        "disease_id": "Diabetes_Type_2",
        "name": "Type 2 Diabetes Mellitus",
        "category": "Metabolic",
        "description": "Chronic insulin resistance and beta-cell dysfunction requiring strict glycemic load control.",
        "guideline_source": "RSSDI 2023 / ICMR Clinical Guidelines",
    },
    {
        "disease_id": "Hypertension",
        "name": "Essential Hypertension",
        "category": "Cardiovascular",
        "description": "Elevated systemic blood pressure (>= 140/90 mmHg) requiring sodium restriction and DASH-aligned diet.",
        "guideline_source": "Cardiological Society of India (CSI) / WHO Hypertension Guidelines",
    },
    {
        "disease_id": "CKD",
        "name": "Chronic Kidney Disease (All Stages)",
        "category": "Renal",
        "description": "Progressive renal function decline. Protein, potassium, phosphorus, and sodium require stage-stratified management.",
        "guideline_source": "KDIGO 2024 Clinical Practice Guidelines",
    },
    {
        "disease_id": "Hyperuricemia_Gout",
        "name": "Hyperuricemia & Gout",
        "category": "Metabolic",
        "description": "Elevated serum uric acid causing articular crystal deposition. Requires strict purine and fructose restriction.",
        "guideline_source": "ICMR Purine Restriction Tables / ACR Gout Guidelines",
    },
    {
        "disease_id": "CAD_Dyslipidemia",
        "name": "CAD & Dyslipidemia",
        "category": "Cardiovascular",
        "description": "Coronary artery disease and lipid disorders. Requires saturated fat minimization and soluble fiber optimization.",
        "guideline_source": "Lipid Association of India (LAI) 2022",
    },
    {
        "disease_id": "NAFLD",
        "name": "Non-Alcoholic Fatty Liver Disease",
        "category": "Hepatic",
        "description": "Hepatic steatosis without alcohol use. Requires avoidance of refined carbohydrates, fructose, and trans fats.",
        "guideline_source": "INASL (Indian National Association for Study of the Liver)",
    },
    {
        "disease_id": "Osteoporosis",
        "name": "Osteoporosis & Osteopenia",
        "category": "Skeletal",
        "description": "Reduced bone mineral density. Requires optimized calcium, phosphorus ratio, and Vitamin D co-factors.",
        "guideline_source": "Indian Society for Bone and Mineral Research (ISBMR)",
    },
    {
        "disease_id": "IBS",
        "name": "Irritable Bowel Syndrome",
        "category": "Gastrointestinal",
        "description": "Functional gut motility disorder requiring avoidance of high-FODMAP foods and fermentable fibers.",
        "guideline_source": "American College of Gastroenterology / ICMR",
    },
]


# ─────────────────────────────────────────────
# DISEASE → NUTRIENT RULES (Triplets)
# source → relation → target + threshold
# ─────────────────────────────────────────────
DISEASE_NUTRIENT_RULES = [

    # ── DIABETES ──────────────────────────────────────────────────────────────
    {"rule_id": "D2_FIB_REQ", "disease_id": "Diabetes_Type_2", "relation_type": "RECOMMENDS",
     "nutrient_id": "fiber", "nutrient_name": "Dietary Fiber",
     "threshold_operator": ">=", "threshold_value": 38.0, "threshold_unit": "g/day",
     "evidence_source": "RSSDI 2023", "weight": 1.0,
     "rationale": "High soluble fiber (>= 38g/d) flattens postprandial glucose curve and reduces HbA1c by 0.5-1.2%."},
    {"rule_id": "D2_SUG_RES", "disease_id": "Diabetes_Type_2", "relation_type": "RESTRICTS",
     "nutrient_id": "sugar", "nutrient_name": "Free Sugars",
     "threshold_operator": "<=", "threshold_value": 5.0, "threshold_unit": "% of total energy",
     "evidence_source": "WHO / RSSDI", "weight": 1.0,
     "rationale": "Free sugar intake beyond 5% of total energy directly drives postprandial hyperglycemia."},
    {"rule_id": "D2_CAL_RES", "disease_id": "Diabetes_Type_2", "relation_type": "RESTRICTS",
     "nutrient_id": "energy", "nutrient_name": "Total Calories",
     "threshold_operator": "<=", "threshold_value": 1800.0, "threshold_unit": "kcal/day",
     "evidence_source": "RSSDI 2023", "weight": 0.8,
     "rationale": "Caloric restriction of 500-750 kcal/d achieves 5-10% weight loss and significant HbA1c reduction."},
    {"rule_id": "D2_PRO_REC", "disease_id": "Diabetes_Type_2", "relation_type": "RECOMMENDS",
     "nutrient_id": "protein", "nutrient_name": "Protein",
     "threshold_operator": ">=", "threshold_value": 0.8, "threshold_unit": "g/kg/day",
     "evidence_source": "ICMR", "weight": 0.7,
     "rationale": "Adequate protein (0.8g/kg) preserves muscle mass during caloric deficit phases."},

    # ── HYPERTENSION ─────────────────────────────────────────────────────────
    {"rule_id": "HTN_NA_RES", "disease_id": "Hypertension", "relation_type": "RESTRICTS",
     "nutrient_id": "sodium", "nutrient_name": "Sodium",
     "threshold_operator": "<=", "threshold_value": 1500.0, "threshold_unit": "mg/day",
     "evidence_source": "CSI / WHO", "weight": 1.0,
     "rationale": "Every 1g reduction in sodium lowers systolic BP by 3-5 mmHg in hypertensive patients."},
    {"rule_id": "HTN_K_REC", "disease_id": "Hypertension", "relation_type": "RECOMMENDS",
     "nutrient_id": "potassium", "nutrient_name": "Potassium",
     "threshold_operator": ">=", "threshold_value": 3500.0, "threshold_unit": "mg/day",
     "evidence_source": "DASH Diet / WHO", "weight": 0.9,
     "rationale": "Potassium (3500-4700mg/d) counteracts sodium-mediated vascular resistance (DASH evidence)."},
    {"rule_id": "HTN_FIB_REC", "disease_id": "Hypertension", "relation_type": "RECOMMENDS",
     "nutrient_id": "fiber", "nutrient_name": "Dietary Fiber",
     "threshold_operator": ">=", "threshold_value": 30.0, "threshold_unit": "g/day",
     "evidence_source": "CSI", "weight": 0.7,
     "rationale": "Dietary fiber reduces plasma cholesterol and synergizes with potassium for vascular protection."},

    # ── CKD (All Stages — Stage-specific thresholds handled in rule engine) ────
    {"rule_id": "CKD_PRO_RES_STD", "disease_id": "CKD", "relation_type": "RESTRICTS",
     "severity_stage": "Stage 3a-3b", "nutrient_id": "protein", "nutrient_name": "Protein",
     "threshold_operator": "<=", "threshold_value": 0.70, "threshold_unit": "g/kg/day",
     "evidence_source": "KDIGO 2024", "weight": 1.0,
     "rationale": "Low protein (0.6-0.7 g/kg) in CKD Stages 3b-5 slows GFR decline by ~35%."},
    {"rule_id": "CKD_PRO_RES_ADV", "disease_id": "CKD", "relation_type": "RESTRICTS",
     "severity_stage": "Stage 4-5", "nutrient_id": "protein", "nutrient_name": "Protein",
     "threshold_operator": "<=", "threshold_value": 0.60, "threshold_unit": "g/kg/day",
     "evidence_source": "KDIGO 2024", "weight": 1.0,
     "rationale": "Very low protein (0.6g/kg) in advanced CKD reduces uremic toxin accumulation."},
    {"rule_id": "CKD_K_RES", "disease_id": "CKD", "relation_type": "RESTRICTS",
     "nutrient_id": "potassium", "nutrient_name": "Potassium",
     "threshold_operator": "<=", "threshold_value": 2000.0, "threshold_unit": "mg/day",
     "evidence_source": "KDIGO 2024", "weight": 1.0,
     "rationale": "Hyperkalemia (K>5.5 mEq/L) causes life-threatening cardiac arrhythmias in CKD patients."},
    {"rule_id": "CKD_P_RES", "disease_id": "CKD", "relation_type": "RESTRICTS",
     "nutrient_id": "phosphorus", "nutrient_name": "Phosphorus",
     "threshold_operator": "<=", "threshold_value": 800.0, "threshold_unit": "mg/day",
     "evidence_source": "KDIGO 2024", "weight": 0.9,
     "rationale": "Phosphorus retention drives secondary hyperparathyroidism and vascular calcification."},
    {"rule_id": "CKD_NA_RES", "disease_id": "CKD", "relation_type": "RESTRICTS",
     "nutrient_id": "sodium", "nutrient_name": "Sodium",
     "threshold_operator": "<=", "threshold_value": 1500.0, "threshold_unit": "mg/day",
     "evidence_source": "KDIGO 2024", "weight": 1.0,
     "rationale": "Sodium restriction controls residual urine output, blood pressure, and oedema in CKD."},

    # ── GOUT / HYPERURICEMIA ─────────────────────────────────────────────────
    {"rule_id": "GOUT_PUR_RES", "disease_id": "Hyperuricemia_Gout", "relation_type": "RESTRICTS",
     "nutrient_id": "purine", "nutrient_name": "Purines",
     "threshold_operator": "<=", "threshold_value": 150.0, "threshold_unit": "mg/day",
     "evidence_source": "ACR Gout Guidelines / ICMR", "weight": 1.0,
     "rationale": "Purines are catabolized to uric acid. Dietary purines account for ~50% of serum urate."},
    {"rule_id": "GOUT_FRU_RES", "disease_id": "Hyperuricemia_Gout", "relation_type": "RESTRICTS",
     "nutrient_id": "fructose", "nutrient_name": "Fructose",
     "threshold_operator": "<=", "threshold_value": 10.0, "threshold_unit": "g/day",
     "evidence_source": "ICMR", "weight": 0.9,
     "rationale": "Fructose stimulates purine catabolism via AMP deaminase, elevating serum uric acid."},

    # ── CAD / DYSLIPIDEMIA ───────────────────────────────────────────────────
    {"rule_id": "CAD_SATFAT_RES", "disease_id": "CAD_Dyslipidemia", "relation_type": "RESTRICTS",
     "nutrient_id": "saturated_fat", "nutrient_name": "Saturated Fat",
     "threshold_operator": "<=", "threshold_value": 7.0, "threshold_unit": "% of total energy",
     "evidence_source": "LAI 2022", "weight": 1.0,
     "rationale": "Every 1% reduction in dietary saturated fat reduces LDL-C by ~1.5 mg/dL."},
    {"rule_id": "CAD_FIB_REC", "disease_id": "CAD_Dyslipidemia", "relation_type": "RECOMMENDS",
     "nutrient_id": "fiber", "nutrient_name": "Soluble Dietary Fiber",
     "threshold_operator": ">=", "threshold_value": 38.0, "threshold_unit": "g/day",
     "evidence_source": "LAI 2022", "weight": 0.9,
     "rationale": "Soluble fiber (>=38g/d) binds bile acids and reduces LDL cholesterol by 5-10%."},
    {"rule_id": "CAD_NA_RES", "disease_id": "CAD_Dyslipidemia", "relation_type": "RESTRICTS",
     "nutrient_id": "sodium", "nutrient_name": "Sodium",
     "threshold_operator": "<=", "threshold_value": 1500.0, "threshold_unit": "mg/day",
     "evidence_source": "CSI / LAI", "weight": 0.8,
     "rationale": "Sodium restriction supports blood pressure control, a major CAD modifiable risk factor."},

    # ── NAFLD ────────────────────────────────────────────────────────────────
    {"rule_id": "NAFLD_FRU_RES", "disease_id": "NAFLD", "relation_type": "RESTRICTS",
     "nutrient_id": "fructose", "nutrient_name": "Fructose / Added Sugars",
     "threshold_operator": "<=", "threshold_value": 10.0, "threshold_unit": "g/day",
     "evidence_source": "INASL", "weight": 1.0,
     "rationale": "Fructose is preferentially converted to hepatic fat via de novo lipogenesis, worsening steatosis."},
    {"rule_id": "NAFLD_FIB_REC", "disease_id": "NAFLD", "relation_type": "RECOMMENDS",
     "nutrient_id": "fiber", "nutrient_name": "Dietary Fiber",
     "threshold_operator": ">=", "threshold_value": 38.0, "threshold_unit": "g/day",
     "evidence_source": "INASL", "weight": 0.9,
     "rationale": "High fiber reduces hepatic fat, improves gut microbiome dysbiosis, and lowers liver enzymes (ALT/AST)."},
    {"rule_id": "NAFLD_SATFAT_RES", "disease_id": "NAFLD", "relation_type": "RESTRICTS",
     "nutrient_id": "saturated_fat", "nutrient_name": "Saturated Fat",
     "threshold_operator": "<=", "threshold_value": 7.0, "threshold_unit": "% of total energy",
     "evidence_source": "INASL", "weight": 0.9,
     "rationale": "Saturated fat directly stimulates hepatocyte lipid droplet accumulation."},

    # ── OSTEOPOROSIS ─────────────────────────────────────────────────────────
    {"rule_id": "OSTEO_CA_REC", "disease_id": "Osteoporosis", "relation_type": "RECOMMENDS",
     "nutrient_id": "calcium", "nutrient_name": "Calcium",
     "threshold_operator": ">=", "threshold_value": 1000.0, "threshold_unit": "mg/day",
     "evidence_source": "ISBMR", "weight": 1.0,
     "rationale": "Calcium 1000-1200mg/day is the primary bone mineral target for maintaining bone mineral density."},
    {"rule_id": "OSTEO_NA_RES", "disease_id": "Osteoporosis", "relation_type": "RESTRICTS",
     "nutrient_id": "sodium", "nutrient_name": "Sodium",
     "threshold_operator": "<=", "threshold_value": 2000.0, "threshold_unit": "mg/day",
     "evidence_source": "ISBMR", "weight": 0.7,
     "rationale": "Excess sodium increases urinary calcium excretion (calciuresis), reducing bone calcium reserves."},

    # ── IBS ──────────────────────────────────────────────────────────────────
    {"rule_id": "IBS_FODMAP_RES", "disease_id": "IBS", "relation_type": "RESTRICTS",
     "nutrient_id": "fodmap_carbs", "nutrient_name": "High-FODMAP Fermentable Carbohydrates",
     "threshold_operator": "AVOID", "threshold_value": None, "threshold_unit": None,
     "evidence_source": "ACG / Monash University", "weight": 1.0,
     "rationale": "FODMAPs (Fermentable Oligo-, Di-, Mono-saccharides And Polyols) cause luminal osmotic distension and fermentation."},
    {"rule_id": "IBS_FIB_RES", "disease_id": "IBS", "relation_type": "RESTRICTS",
     "nutrient_id": "insoluble_fiber", "nutrient_name": "Insoluble Fiber (Excess)",
     "threshold_operator": "<=", "threshold_value": 15.0, "threshold_unit": "g/day",
     "evidence_source": "ACG", "weight": 0.8,
     "rationale": "Excess insoluble fiber accelerates gut transit and worsens IBS-D diarrhea subtype symptoms."},
]


# ─────────────────────────────────────────────
# DISEASE → FOOD RULES
# ─────────────────────────────────────────────
DISEASE_FOOD_RULES = [
    # Diabetes
    {"rule_id": "D2_AVOID_WHITRICE", "disease_id": "Diabetes_Type_2", "food_id": "IFCT_CER_04",
     "food_name": "Polished White Rice", "relation_type": "AVOIDS",
     "reason": "GI 73 - directly spikes postprandial glucose. Use Brown Rice or Millets.", "evidence_source": "RSSDI"},
    {"rule_id": "D2_SUIT_BARNYARD", "disease_id": "Diabetes_Type_2", "food_id": "IFCT_MIL_01",
     "food_name": "Barnyard Millet (Sanwa)", "relation_type": "SUITABLE_FOR",
     "reason": "GI 42 - low glycemic load with resistant starch; ideal for diabetic meal plans.", "evidence_source": "RSSDI"},
    {"rule_id": "D2_SUIT_KARELA", "disease_id": "Diabetes_Type_2", "food_id": "IFCT_VEG_01",
     "food_name": "Bitter Gourd (Karela)", "relation_type": "SUITABLE_FOR",
     "reason": "Contains charantin and polypeptide-p with insulin-mimicking hypoglycemic action.", "evidence_source": "ICMR"},
    {"rule_id": "D2_SUIT_OATS", "disease_id": "Diabetes_Type_2", "food_id": "IFCT_CER_01",
     "food_name": "Rolled Oats", "relation_type": "SUITABLE_FOR",
     "reason": "Beta-glucan soluble fiber reduces postprandial glucose spike by 40-50%.", "evidence_source": "RSSDI"},

    # Hypertension
    {"rule_id": "HTN_SUIT_MORINGA", "disease_id": "Hypertension", "food_id": "IFCT_LEA_01",
     "food_name": "Moringa Leaves (Murungai Keerai)", "relation_type": "SUITABLE_FOR",
     "reason": "High potassium (337mg/100g) and dietary nitrates support vascular relaxation.", "evidence_source": "CSI"},
    {"rule_id": "HTN_SUIT_LAUKI", "disease_id": "Hypertension", "food_id": "IFCT_VEG_02",
     "food_name": "Bottle Gourd (Lauki)", "relation_type": "SUITABLE_FOR",
     "reason": "Ultra-low sodium (1.8mg/100g) and diuretic properties. Excellent for BP management.", "evidence_source": "CSI"},
    {"rule_id": "HTN_SUIT_FLAX", "disease_id": "Hypertension", "food_id": "IFCT_NUT_01",
     "food_name": "Flaxseeds", "relation_type": "SUITABLE_FOR",
     "reason": "Omega-3 ALA (8.5g/tbsp) reduces systolic BP 6-10 mmHg with 12-week supplementation.", "evidence_source": "CSI"},

    # CKD
    {"rule_id": "CKD_SUIT_RIDGEGOURD", "disease_id": "CKD", "food_id": "IFCT_VEG_03",
     "food_name": "Ridge Gourd (Peerkangai)", "relation_type": "SUITABLE_FOR",
     "reason": "Low potassium (95mg/100g) and low phosphorus (18mg/100g). Renal-safe vegetable.", "evidence_source": "KDIGO"},
    {"rule_id": "CKD_SUIT_LAUKI", "disease_id": "CKD", "food_id": "IFCT_VEG_02",
     "food_name": "Bottle Gourd (Lauki)", "relation_type": "SUITABLE_FOR",
     "reason": "Ultra-low potassium (87mg/100g) and phosphorus (12mg/100g). Best vegetable for CKD 3-4.", "evidence_source": "KDIGO"},
    {"rule_id": "CKD_SUIT_EGGWHITE", "disease_id": "CKD", "food_id": "IFCT_EGG_01",
     "food_name": "Boiled Egg White", "relation_type": "SUITABLE_FOR",
     "reason": "Pure albumin protein (10.9g/100g) with very low phosphorus (15mg/100g). Best CKD protein source.", "evidence_source": "KDIGO"},

    # Gout
    {"rule_id": "GOUT_SUIT_CURD", "disease_id": "Hyperuricemia_Gout", "food_id": "IFCT_DAI_01",
     "food_name": "Low-Fat Curd (Dahi)", "relation_type": "SUITABLE_FOR",
     "reason": "Dairy protein is purine-free and associated with reduced serum uric acid levels.", "evidence_source": "ICMR"},
    {"rule_id": "GOUT_AVOID_ROHU", "disease_id": "Hyperuricemia_Gout", "food_id": "IFCT_FIS_01",
     "food_name": "Rohu Fish", "relation_type": "AVOIDS",
     "reason": "Fish contains moderate-high purines (80-150mg/100g). Use sparingly; monitor uric acid.", "evidence_source": "ACR"},

    # CAD
    {"rule_id": "CAD_SUIT_OATS", "disease_id": "CAD_Dyslipidemia", "food_id": "IFCT_CER_01",
     "food_name": "Rolled Oats", "relation_type": "SUITABLE_FOR",
     "reason": "Beta-glucan reduces LDL-C by 5-10% with regular consumption.", "evidence_source": "LAI"},
    {"rule_id": "CAD_SUIT_WALNUT", "disease_id": "CAD_Dyslipidemia", "food_id": "IFCT_NUT_03",
     "food_name": "Raw Walnuts", "relation_type": "SUITABLE_FOR",
     "reason": "PUFA-rich (ALA, LA) and polyphenols reduce LDL oxidation and endothelial inflammation.", "evidence_source": "LAI"},

    # NAFLD
    {"rule_id": "NAFLD_SUIT_MORINGA", "disease_id": "NAFLD", "food_id": "IFCT_LEA_01",
     "food_name": "Moringa Leaves", "relation_type": "SUITABLE_FOR",
     "reason": "Isothiocyanates in moringa reduce hepatic lipid peroxidation and steatosis markers.", "evidence_source": "INASL"},

    # Osteoporosis
    {"rule_id": "OSTEO_SUIT_RAGI", "disease_id": "Osteoporosis", "food_id": "IFCT_MIL_03",
     "food_name": "Finger Millet (Ragi)", "relation_type": "SUITABLE_FOR",
     "reason": "Highest grain calcium content (344mg/100g). Cornerstone food for Indian bone health.", "evidence_source": "ISBMR"},
    {"rule_id": "OSTEO_SUIT_SESAME", "disease_id": "Osteoporosis", "food_id": "IFCT_NUT_02",
     "food_name": "Sesame Seeds (Til)", "relation_type": "SUITABLE_FOR",
     "reason": "Exceptional calcium (1450mg/100g) and magnesium; highest plant calcium source.", "evidence_source": "ISBMR"},
]


def seed_knowledge_graph():
    db = SessionLocal()
    try:
        print("[*] Seeding Clinical Knowledge Graph...")

        # ── 1. Disease Entities ──────────────────────────────────
        d_inserted = 0
        for d in DISEASE_ENTITIES:
            existing = db.query(Disease).filter(Disease.disease_id == d["disease_id"]).first()
            if not existing:
                db.add(Disease(**d))
                d_inserted += 1
        db.flush()
        print(f"    [+] Diseases: {d_inserted} new / {len(DISEASE_ENTITIES)} total")

        # ── 2. Disease → Nutrient Rules ──────────────────────────
        nr_inserted = 0
        for r in DISEASE_NUTRIENT_RULES:
            existing = db.query(DiseaseNutrientRule).filter(DiseaseNutrientRule.rule_id == r["rule_id"]).first()
            if not existing:
                r_data = {
                    "rule_id": r["rule_id"],
                    "disease_id": r["disease_id"],
                    "severity_stage": r.get("severity_stage", "All"),
                    "relation_type": r["relation_type"],
                    "nutrient_id": r["nutrient_id"],
                    "nutrient_name": r["nutrient_name"],
                    "threshold_operator": r["threshold_operator"],
                    "threshold_value": r.get("threshold_value"),
                    "threshold_unit": r.get("threshold_unit"),
                    "weight": r.get("weight", 1.0),
                    "evidence_source": r.get("evidence_source", "ICMR"),
                    "rationale": r.get("rationale", ""),
                }
                db.add(DiseaseNutrientRule(**r_data))
                nr_inserted += 1
        db.flush()
        print(f"    [+] Disease→Nutrient Rules: {nr_inserted} new / {len(DISEASE_NUTRIENT_RULES)} total")

        # ── 3. Disease → Food Rules ──────────────────────────────
        fr_inserted = 0
        for r in DISEASE_FOOD_RULES:
            existing = db.query(DiseaseFoodRule).filter(DiseaseFoodRule.rule_id == r["rule_id"]).first()
            if not existing:
                db.add(DiseaseFoodRule(**r))
                fr_inserted += 1
        db.flush()
        print(f"    [+] Disease→Food Rules: {fr_inserted} new / {len(DISEASE_FOOD_RULES)} total")

        # ── 4. Knowledge Graph Nodes (Entities) ──────────────────
        GRAPH_NODES = []

        # Disease nodes
        for d in DISEASE_ENTITIES:
            GRAPH_NODES.append({
                "node_id": f"Cond:{d['disease_id']}",
                "node_type": "Disease",
                "label": d["name"],
                "attributes_json": json.dumps({"category": d["category"], "guideline": d["guideline_source"]}),
            })

        # Nutrient nodes (distinct nutrients from rules)
        seen_nutrients = {}
        for r in DISEASE_NUTRIENT_RULES:
            if r["nutrient_id"] not in seen_nutrients:
                seen_nutrients[r["nutrient_id"]] = r["nutrient_name"]
        for nid, nname in seen_nutrients.items():
            GRAPH_NODES.append({
                "node_id": f"Nutr:{nid}",
                "node_type": "Nutrient",
                "label": nname,
                "attributes_json": json.dumps({"unit": "mg/g/kcal"}),
            })

        # Food nodes from food rules
        seen_foods = {}
        for r in DISEASE_FOOD_RULES:
            if r["food_id"] not in seen_foods:
                seen_foods[r["food_id"]] = r["food_name"]
        for fid, fname in seen_foods.items():
            GRAPH_NODES.append({
                "node_id": f"Food:{fid}",
                "node_type": "Food",
                "label": fname,
                "attributes_json": json.dumps({"source": "IFCT 2017"}),
            })

        # Diet nodes
        for diet in ["Vegetarian", "Vegan", "Eggetarian", "Non-Vegetarian", "Jain"]:
            GRAPH_NODES.append({
                "node_id": f"Diet:{diet}",
                "node_type": "Diet",
                "label": diet,
                "attributes_json": json.dumps({}),
            })

        # Region nodes
        for region in ["South India", "North India", "West India", "East India", "All-India"]:
            GRAPH_NODES.append({
                "node_id": f"Region:{region}",
                "node_type": "Region",
                "label": region,
                "attributes_json": json.dumps({}),
            })

        # Season nodes
        for season in ["Winter", "Summer", "Monsoon", "Post-Monsoon"]:
            GRAPH_NODES.append({
                "node_id": f"Season:{season}",
                "node_type": "Season",
                "label": season,
                "attributes_json": json.dumps({}),
            })

        node_inserted = 0
        for n in GRAPH_NODES:
            existing = db.query(KnowledgeGraphNode).filter(KnowledgeGraphNode.node_id == n["node_id"]).first()
            if not existing:
                db.add(KnowledgeGraphNode(**n))
                node_inserted += 1
        db.flush()
        print(f"    [+] Graph Nodes: {node_inserted} new / {len(GRAPH_NODES)} total")

        # ── 5. Knowledge Graph Edges (Relations) ─────────────────
        GRAPH_EDGES = []

        # Disease→Nutrient edges
        for r in DISEASE_NUTRIENT_RULES:
            GRAPH_EDGES.append({
                "edge_id": f"E_{r['rule_id']}",
                "source_node_id": f"Cond:{r['disease_id']}",
                "relation_type": r["relation_type"],
                "target_node_id": f"Nutr:{r['nutrient_id']}",
                "weight": r.get("weight", 1.0),
                "attributes_json": json.dumps({
                    "threshold": r.get("threshold_value"),
                    "unit": r.get("threshold_unit"),
                    "source": r.get("evidence_source"),
                }),
            })

        # Disease→Food edges
        for r in DISEASE_FOOD_RULES:
            GRAPH_EDGES.append({
                "edge_id": f"E_{r['rule_id']}",
                "source_node_id": f"Cond:{r['disease_id']}",
                "relation_type": r["relation_type"],
                "target_node_id": f"Food:{r['food_id']}",
                "weight": 1.0,
                "attributes_json": json.dumps({"reason": r.get("reason", "")}),
            })

        # Food→Diet edges (foods tagged vegan/vegetarian etc.)
        food_diet_map = [
            ("IFCT_MIL_01", "Vegetarian"), ("IFCT_LEA_01", "Vegan"),
            ("IFCT_EGG_01", "Eggetarian"), ("IFCT_FIS_01", "Non-Vegetarian"),
        ]
        for fid, diet in food_diet_map:
            GRAPH_EDGES.append({
                "edge_id": f"E_DIET_{fid}_{diet}",
                "source_node_id": f"Food:{fid}",
                "relation_type": "SUITABLE_FOR_DIET",
                "target_node_id": f"Diet:{diet}",
                "weight": 1.0,
                "attributes_json": json.dumps({}),
            })

        edge_inserted = 0
        for e in GRAPH_EDGES:
            existing = db.query(KnowledgeGraphEdge).filter(KnowledgeGraphEdge.edge_id == e["edge_id"]).first()
            if not existing:
                db.add(KnowledgeGraphEdge(**e))
                edge_inserted += 1
        db.flush()
        print(f"    [+] Graph Edges: {edge_inserted} new / {len(GRAPH_EDGES)} total")

        db.commit()
        print(f"[+] Clinical Knowledge Graph seeding complete.")
        print(f"    Summary: {d_inserted} Diseases | {nr_inserted} Nutrient Rules | {fr_inserted} Food Rules | {node_inserted} Nodes | {edge_inserted} Edges")

    except Exception as e:
        db.rollback()
        print(f"[!] Seeding error: {e}")
        raise
    finally:
        db.close()


if __name__ == "__main__":
    Base.metadata.create_all(bind=engine)
    seed_knowledge_graph()
