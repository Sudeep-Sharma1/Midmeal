# ArogyaGraph AI

> **Personalized Multi-Disease Nutrition & Meal Planning System**  
> *A Clinical-Grade Heterogeneous Graph Neural Network and Temporal SBR Framework for Indian Chronic Disease Management.*

---

## 1. Project Overview
**ArogyaGraph AI** is an advanced clinical nutrition recommendation platform designed specifically for the Indian population. It reconciles multi-disease medical conditions, authentic regional Indian food compositions, local mandi wholesale/retail price fluctuations, and seasonal produce availability into a cohesive, personalized, and financially accessible 4-meal daily and 7-day weekly meal plan.

---

## 2. Problem Statement
* **Multi-Morbidity Complexity**: Standard nutrition applications treat diseases in isolation. When a patient has both Type 2 Diabetes and CKD Stage 4, standard diabetic diets (high potassium, high protein) can cause severe clinical harm (hyperkalemia and uremic toxicity).
* **Western Food Bias**: Existing commercial apps recommend Western foods (quinoa, salmon, blueberries, kale) that are culturally unfamiliar, costly, and unavailable in regional Indian markets.
* **Economic & Seasonal Disconnect**: Food affordability in India is highly seasonal. Meal planning without local mandi price intelligence leads to high grocery expenditure and poor long-term adherence.

---

## 3. Objectives
1. **Clinical Multi-Disease Safety**: Eliminate cross-disease dietary conflicts using formal clinical knowledge triplets (RSSDI, CSI, KDIGO, LAI, ICMR).
2. **Authentic Indian Nutrition**: Model 3,200+ raw and prepared Indian foods from ICMR-NIN IFCT (2017) across 11 food groups.
3. **Graph Neural Network Relational Reasoning**: Deploy a 2-hop / 3-hop Heterogeneous GNN to learn non-linear food-nutrient-disease compatibility vectors.
4. **Seasonal–Budget–Replacement (SBR) Optimization**: Generate complete 4-meal plans within daily budgets (e.g. ₹200–₹300/day) with instant 1-click latent cosine substitutions.
5. **Monotony Prevention**: Enforce dynamic 7-day meal diversity via exponential habit decay modeling.
6. **Zero Hardcoding & Real-Time Reactivity**: Provide dynamic user intake without default assumptions, synchronizing progress and updates instantly.

---

## 4. Main Features
* 👤 **Dynamic Patient Intake Engine**: Dynamic calculation of Asian-Indian BMI, Mifflin-St Jeor BMR, and TDEE with clinical calorie deficit adjustments.
* 🩺 **Multi-Disease Interaction Handler**: Concurrently processes Type 2 Diabetes, Hypertension, CKD Stages 3–4, Hyperuricemia/Gout, CAD/Dyslipidemia, NAFLD, and Osteoporosis.
* 🛡️ **Zero-Tolerance Allergen & Diet Hard Filtering**: Pre-filters foods against allergens (peanuts, gluten, dairy, etc.) and diet types (Veg, Vegan, Jain, etc.).
* 🧠 **PyTorch Hetero-GNN Recommender**: Margin Ranking Loss trained dual-head graph network for clinical safety and personalized compatibility ranking.
* 🍽️ **Temporal 4-Meal Sequencer**: Daily distribution (Breakfast 25%, Lunch 35%, Snack 10%, Dinner 30%) with postprandial glycemic stabilization.
* 🔄 **Latent-Space SBR Ingredient Replacement**: Real-time vector search ($\ge 0.90$ cosine similarity) for affordable, seasonal ingredient alternatives.
* 📅 **7-Day Dynamic Meal Planner**: Memory-decay diversity sequencer that prevents repetitive meals across the week.
* 📊 **Interactive Real-Time Health & Budget Dashboard**: Instant progress tracking, macro/micro gauges, and interactive canvas knowledge graph explorer.

---

## 5. System Architecture

```
                               ┌─────────────────────────────────────────┐
                               │         LIVE USER INTAKE FORM           │
                               │ Demographics • Diseases • Budget • Diet │
                               └────────────────────┬────────────────────┘
                                                    │
                                                    ▼
 ┌───────────────────────────┐         ┌───────────────────────────┐         ┌───────────────────────────┐
 │   Dataset 1: IFCT 2017    │         │ Dataset 3: Clinical Graph │         │   Dataset 4: Mandi SBR    │
 │   3,200+ Indian Foods     │         │  2,870+ Clinical Rules    │         │  19,650+ Seasonal Prices  │
 └─────────────┬─────────────┘         └─────────────┬─────────────┘         └─────────────┬─────────────┘
               │                                     │                                     │
               └───────────────────────┬─────────────┴─────────────────────────────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │   HETEROGENEOUS GRAPH (GNN)   │
                       │  User ➔ Cond ➔ Nutr ➔ Food    │
                       │   3-Hop Relational Passing    │
                       └───────────────┬───────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │     SBR OPTIMIZATION LAYER    │
                       │ Seasonal Mandi • Daily Budget │
                       │    Latent Cosine Swap Engine  │
                       └───────────────┬───────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │  4-MEAL & 7-DAY DIVERSITY     │
                       │  Habit Decay Sequencer        │
                       └───────────────┬───────────────┘
                                       │
                                       ▼
                       ┌───────────────────────────────┐
                       │    FASTAPI BACKEND & UI       │
                       │ Reactive State • Live Gauges  │
                       └───────────────────────────────┘
```

---

## 6. Datasets
1. **Dataset 1: Indian Food Composition (IFCT 2017)**: 3,216 food entries, 19 nutritional metrics (Calories, Protein, Carbohydrates, Fat, Dietary Fiber, Free Sugar, Sodium, Potassium, Phosphorus, Calcium, Iron, GI, etc.) published by ICMR-NIN Hyderabad.
2. **Dataset 2: Dietary Reference Intakes (ICMR RDA)**: 3,640 demographic profiles across age groups (18–100), body weights, heights, and physical activity levels.
3. **Dataset 3: Clinical Condition Knowledge Graph**: 2,873 clinical triplets mapping diseases to nutrient constraints (`RESTRICTS`, `REQUIRES`) and direct food signals (`CONTRAINDICATES`, `BENEFITS_FROM`).
4. **Dataset 4: Seasonal Mandi Price Index**: 19,656 Agmarknet price records covering 9 Indian states across all 12 calendar months with wholesale/retail rates and availability tiers (`High`, `Medium`, `Low`, `Off-Season`).

---

## 7. Knowledge Graph Schema
* **Node Entities**: `User`, `Medical Condition`, `Nutrient`, `Food Item`, `Allergen`, `Region / State`.
* **Relational Edges**:
  * `(User) ──[HAS_CONDITION]──> (Condition)`
  * `(User) ──[HAS_ALLERGY]──> (Allergen)`
  * `(Condition) ──[RESTRICTS / REQUIRES]──> (Nutrient)`
  * `(Condition) ──[CONTRAINDICATES / BENEFITS_FROM]──> (Food)`
  * `(Food) ──[CONTAINS_NUTRIENT]──> (Nutrient)`
  * `(Food) ──[AVAILABLE_IN]──> (Region)`

---

## 8. Heterogeneous Graph Neural Network (Hetero-GNN)
* **2-Hop / 3-Hop Message Passing**:
  * **Hop 0**: Gated attention over user condition nodes to modulate personal multi-morbidity representations.
  * **Hop 1**: Nutrients aggregate repulsive vectors from restrictions and attractive vectors from therapeutic requirements.
  * **Hop 2**: Food nodes aggregate updated nutrient vectors and direct clinical edges into 64-dimensional latent embeddings.
* **Loss Function**: Margin Ranking Loss ($\mathcal{L} = 0.7\mathcal{L}_{\text{clinical}} + 0.3\mathcal{L}_{\text{personalized}}$) evaluated on positive vs contraindicated food pairs.

---

## 9. Seasonal–Budget–Replacement (SBR) Framework
* **Seasonal Filtering ($S$)**: Recommends high-availability, locally harvested produce.
* **Budget Optimization ($B$)**: Assembles 4 meals such that $\sum \text{Cost}(\text{Meal}_i) \le \text{Daily Budget}$, maximizing nutrient delivery per rupee.
* **Replacement Search ($R$)**: High-dimensional cosine vector search in GNN latent space for nutrient-identical, budget-friendly swaps.

---

## 10. Personalized Recommendation Engine
The engine executes in four distinct stages:
1. **Dynamic Physiological Profiling**: User BMI, BMR, TDEE, and disease-adjusted nutrient bounds calculated via `src/user_engine.py`.
2. **Hard Allergen & Diet Filtering**: Instant exclusion of contraindicated allergens and non-conforming diet types.
3. **GNN Candidate Scoring**: High-dimensional link prediction ranking safe candidate foods.
4. **SBR Meal Allocation**: Knapsack-style caloric and cost assignment into 4 daily meals.

---

## 11. Food Replacement Mechanism
* Real-time 1-click ingredient substitution.
* Computes cosine similarity between current food embedding $h_{f_1}$ and candidate replacement $h_{f_2}$.
* Verifies condition safety, allergen clearance, budget savings ($\le 1.15\times$ original cost), and macronutrient parity ($\pm 15\%$).
* Immediately recalculates and updates total daily calorie, macro, and budget meters.

---

## 12. 4-Meal Plan Architecture
* 🌅 **Breakfast (25% Daily Calories)**: Low Glycemic Index staple + fresh fruit / probiotic booster.
* ☀️ **Lunch (35% Daily Calories)**: High-fiber staple + protein dal/legume + regional vegetable preparation.
* 🍵 **Evening Snack (10% Daily Calories)**: Low-GI seeds/roasted sprouts + herbal infusion/buttermilk.
* 🌙 **Dinner (30% Daily Calories)**: Light digestible grain/soup + steamed vegetable/dal with low sodium.

---

## 13. 7-Day Planner & Diversity Sequencer
* Integrates a Recurrent Habit Sequencer with exponential memory decay:
  $$\text{Score}_{\text{final}}(f) = \text{Score}_{\text{GNN}}(f) - \sum_{k=1}^{M} \lambda \cdot e^{-\alpha \cdot k} \cdot \mathbb{I}(f = f_k)$$
* Eliminates dietary monotony by varying daily breakfasts, dals, and vegetables across Monday through Sunday.

---

## 14. Progress Tracking & Real-Time Updates
* **Zero Disruption Rule**: No annoying modal dialogs or "Are you sure?" confirmations for daily routine tracking.
* **Immediate Local State Updates**: Clicking "Meal Completed" instantly toggles visual state, adds calories to consumed total, updates progress rings, and persists to the database asynchronously.

---

## 15. User Input System (No Silent Assumptions)
* **Strict Non-Assumption Principle**: No hardcoded dummy data as user profiles. All demographic (age, gender, height, weight, activity), clinical (conditions, stage, allergies), and economic (budget, state, diet) values are collected from the user.
* Clear separation of test/benchmark presets from live user profiles.

---

## 16. Technology Stack
* **Core Backend**: Python 3.10+, FastAPI (ASGI high-performance server), Uvicorn.
* **AI & Graph Framework**: PyTorch, PyTorch Geometric / Custom Heterogeneous Message Passing Layers, NumPy, Pandas, Scipy.
* **Database**: SQLite3 with 3-tier normalized relational schema.
* **Frontend**: Vanilla HTML5, Vanilla CSS3 (Custom Glassmorphism Design System, responsive layouts), Vanilla Modern JavaScript (ES6+, Canvas API for Graph Rendering).

---

## 17. Database Plan (SQLite Schema)
* `users`: `user_id (PK)`, `name`, `age`, `gender`, `height_cm`, `weight_kg`, `bmi`, `bmi_category`, `activity_level`, `diet_type`, `location`, `month`, `daily_budget`, `bmr_kcal`, `tdee_kcal`.
* `user_conditions`: `id (PK)`, `user_id (FK)`, `condition_id`.
* `user_allergies`: `id (PK)`, `user_id (FK)`, `allergy_id`.
* `meal_plans`: `plan_id (PK)`, `user_id (FK)`, `day_of_week`, `meal_type`, `food_id`, `portion_g`, `cost_inr`, `calories_kcal`.
* `meal_logs`: `log_id (PK)`, `user_id (FK)`, `timestamp`, `meal_type`, `food_id`, `is_completed`.

---

## 18. API Plan
* `POST /api/profile`: Calculate BMI, BMR, TDEE, and clinical nutrient bounds.
* `POST /api/recommend`: Run GNN + SBR to generate personalized 4-meal and 7-day plans.
* `POST /api/replace`: Query GNN latent space for nutrient-preserving ingredient substitutes.
* `GET /api/graph`: Deliver knowledge graph nodes and edges for dynamic Canvas visualization.
* `GET /api/stats`: Return dataset summary statistics and graph connectivity metrics.
* `POST /api/meal-status`: Log meal completion and synchronize daily progress in real-time.

---

## 19. Frontend Plan
* **Dark-Mode Healthcare Aesthetic**: Deep navy/slate background (`#0A1128`, `#001F54`), cyan/teal accents (`#00E5FF`, `#00B4D8`), and soft gold (`#FFD166`).
* **Live Interactive Canvas**: Particle animation visualizing multi-hop message propagation from User $\rightarrow$ Condition $\rightarrow$ Nutrient $\rightarrow$ Food.
* **Dynamic Donut & Progress Bars**: Real-time calorie and nutrient quota gauges.
* **Evaluator Presentation Mode**: Built-in 13-slide interactive presentation deck for final-year project reviews.

---

## 20. Testing Strategy
* `test_01_user_anthropometrics`: BMI, BMR, TDEE equations, and ICMR Asian-Pacific classifications.
* `test_02_user_sqlite_storage`: Normalized relational CRUD operations and relational integrity.
* `test_03_hetero_gnn_scoring`: GNN ranking accuracy and zero-tolerance allergen filtering.
* `test_04_sbr_meal_planning`: 4-meal sequencing within budget and calorie targets.
* `test_05_latent_ingredient_replacement`: Latent cosine similarity ($\ge 0.90$) and nutrient stability.
* `test_06_7day_temporal_planner`: Multi-day diversity and repetition avoidance verification.

---

## 21. Future CGM / Multi-Omics Extension
* **Continuous Glucose Monitoring (CGM)**: Ingestion of live interstitial glucose streams to dynamically refine glycemic index rankings.
* **Multi-Omics & Microbiome Modeling**: Modeling SCFA output based on dietary fiber prebiotic fermentation.
* **Wearable Integration**: Synchronizing live caloric burn via Health Connect APIs.

---

## 22. Medical Disclaimer
> **IMPORTANT NOTICE**:  
> ArogyaGraph AI is developed as an academic and technological research system for algorithmic nutrition modeling. It is **NOT** a certified medical device and does not offer direct medical diagnosis or treatment. Dietary management for chronic conditions must always be monitored by qualified healthcare professionals and clinical dietitians.

---

## 23. Limitations
* Clinical rules are derived from published national/international guidelines and do not replace personalized in-person clinical pathology consultations.
* Food composition values are derived from standard ICMR-NIN IFCT laboratory averages; real-world preparation variations (oil, salt) may alter exact nutrient delivery.
* Mandi prices represent state-level Agmarknet averages and may vary by specific local neighborhood vendors.
