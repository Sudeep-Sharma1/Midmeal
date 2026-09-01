# ArogyaGraph AI — Comprehensive Project Specification

## 1. Project Title & Overview
**Project Title**: **ArogyaGraph AI: Personalized Multi-Disease Nutrition & Meal Planning System**  
**Sub-title**: Clinical-grade AI nutrition engine tailored for Indian dietary patterns, multi-morbid chronic disease interactions, regional seasonality, and daily financial budgets.

---

## 2. Executive Summary & Objective
ArogyaGraph AI is a personalized healthcare and clinical nutrition platform specifically engineered to address the complex nutritional requirements of individuals—particularly adults and elders managing single or co-occurring chronic conditions (such as Type 2 Diabetes, Hypertension, Chronic Kidney Disease Stages 3–4, Hyperuricemia/Gout, Coronary Artery Disease/Dyslipidemia, NAFLD, and Osteoporosis). 

Unlike commercial calorie counters that offer generic western recipes without clinical disease contraindication checks, ArogyaGraph AI combines:
1. **ICMR-NIN Indian Food Composition Tables (IFCT 2017)** covering 3,200+ foods with 19 nutritional and culinary parameters.
2. **Clinical Multi-Disease Knowledge Graph** comprising 2,870+ validated clinical triplets from RSSDI, CSI, KDIGO, LAI, and ICMR guidelines.
3. **Multi-Hop Heterogeneous Graph Neural Network (Hetero-GNN)** running 2-hop/3-hop relational message passing across `User ➔ Condition ➔ Nutrient ➔ Food` nodes.
4. **Seasonal–Budget–Replacement (SBR) Optimization Engine** that assembles affordable, locally sourced 4-meal daily sequences and enables 1-click nutrient-preserving latent cosine substitutions.
5. **Temporal Diversity & 7-Day Habit Sequencer** with exponential repetition penalty decay to prevent food fatigue.
6. **Reactive Real-Time Dashboard** delivering dynamic state synchronizations, visual graph explorations, and instant feedback without disruptive popups or alerts.

---

## 3. Problem Statement & Clinical Gap
### The Triple Challenge in Indian Clinical Nutrition:
1. **The Multi-Morbidity Dilemma**: Over 60% of Indian adults over 45 with chronic disease have at least two co-existing conditions (e.g., Diabetes + Hypertension, or Diabetes + CKD). Dietary interventions often conflict (e.g., high potassium foods beneficial in hypertension can cause fatal hyperkalemia in CKD Stage 4).
2. **Dietary Non-Adherence & Cultural Incongruence**: Existing digital nutrition apps prioritize Western foods (e.g., quinoa, kale, salmon, blueberries) that are culturally unfamiliar, prohibitively expensive, and unavailable in regional Indian mandis.
3. **Economic & Seasonal Friction**: Food prices in India fluctuate drastically by season and state. Diets must be dynamic, recommending foods when they are nutritionally dense, in-season, and within daily budgets (e.g., ₹150–₹300/day).

---

## 4. Target Diseases & Clinical Nutrient Rules

| Clinical Condition | Primary Clinical Guidelines | Key Nutrient Targets & Restraints | Direct Food Exclusions / Inclusions |
| :--- | :--- | :--- | :--- |
| **Type 2 Diabetes Mellitus** | RSSDI & ICMR Guidelines | • Dietary Fiber $\ge 35\text{ g/day}$<br>• Free sugar $\le 5\%$ total energy<br>• Calorie deficit (10–15% for weight loss)<br>• Low Glycemic Load | • **Exclude**: Refined grains (Maida), high GI polished rice, sugary beverages, deep-fried sweets.<br>• **Include**: Millets (Barnyard, Foxtail, Ragi), whole pulses, leafy vegetables, bitter gourd, fenugreek. |
| **Hypertension (HTN)** | Cardiological Society of India (CSI), WHO | • Sodium limit $\le 1,500\text{ mg/day}$<br>• Potassium target $\ge 3,500\text{ mg/day}$ (if non-renal)<br>• High Magnesium, Calcium (DASH-aligned) | • **Exclude**: Pickles (Achar), papads, salted snacks, packaged gravies, processed cheeses.<br>• **Include**: Drumstick (Murungai), garlic, amla, bottle gourd, unsalted seeds. |
| **Chronic Kidney Disease (CKD Stages 3–4)** | KDIGO Guidelines | • Strict Protein ceiling: $0.6 - 0.8\text{ g/kg body weight/day}$<br>• Sodium $\le 1,500\text{ mg/day}$<br>• Strict Potassium cap $\le 2,000\text{ mg/day}$<br>• Strict Phosphorus cap $\le 800\text{ mg/day}$ | • **Exclude**: High-potassium fruits (bananas, coconut water), high-phosphorus dairy/lentils, leached foods.<br>• **Include**: Controlled servings of steamed bottle gourd, ridge gourd, sago, white rice in controlled portions. |
| **Hyperuricemia & Gout** | ICMR Purine Disorder Protocols | • Strict Low-Purine intake<br>• Alkaline-promoting foods<br>• High hydration support | • **Exclude**: High-purine pulses (red masoor, rajma in excess), seafood, organ meats, spinach/cauliflower in acute phases.<br>• **Include**: Low-purine cereals, cherries, lime water, dairy milk/curd (purine-free protein source). |
| **CAD & Dyslipidemia** | Lipid Association of India (LAI) | • Saturated fat $\le 7\%$ total energy<br>• Zero industrial Trans Fats<br>• High Soluble Fiber ($\ge 15\text{ g}$)<br>• Omega-3 to Omega-6 balance | • **Exclude**: Vanaspati/dalda, coconut oil excess, full-fat ghee excess, commercial bakery.<br>• **Include**: Mustard oil, flaxseeds, walnuts, oats, fenugreek, legumes. |
| **NAFLD (Fatty Liver)** | INASL Protocols | • Low GI carbohydrates<br>• High Choline and Antioxidants<br>• Avoid Fructose & HFCS | • **Exclude**: High-fructose corn syrup, refined white flours, sweetened juices.<br>• **Include**: Green leafy vegetables, turmeric, coffee/green tea, sprouted legumes. |
| **Osteoporosis / Osteopenia** | ISBMR Guidelines | • Calcium target $\ge 1,000 - 1,200\text{ mg/day}$<br>• Vitamin D synergists<br>• Calcium-to-Phosphorus balance ($\sim 1:1$) | • **Exclude**: Excessive sodium, excess caffeine, carbonated colas.<br>• **Include**: Ragi (Finger millet), sesame seeds (Til), curd, paneer, moringa leaves. |

---

## 5. User Input System (No Silent Assumptions Rule)

### Zero Hardcoding Mandate
To ensure clinical validity and user personalization, the system strictly forbids silent defaults or hardcoded user profiles for real recommendations. All user inputs must be collected through the dynamic UI or API.

### Required User Input Matrix

| Category | Input Field | Data Type | Validation / Options | Impact on System |
| :--- | :--- | :--- | :--- | :--- |
| **Demographics** | `name` | String | Non-empty text | User identification & profile header |
| | `age` | Integer | 18 – 100 years | BMR, RDA nutrient tier, age-specific physiological adjustments |
| | `gender` | Enum | Male, Female, Other | Mifflin-St Jeor BMR formulation & baseline RDA |
| **Anthropometrics** | `height_cm` | Float | 120.0 – 220.0 cm | BMI calculation, ideal body weight calculation |
| | `weight_kg` | Float | 30.0 – 200.0 kg | BMI calculation, TDEE, protein quota ($g/kg$) |
| | `activity_level` | Enum | Sedentary ($1.2\times$), Light ($1.375\times$), Moderate ($1.55\times$), Active ($1.725\times$), Heavy ($1.9\times$) | TDEE energy multiplier |
| **Clinical Profile** | `medical_conditions` | Array[Enum] | Multi-select: Type 2 Diabetes, Hypertension, CKD Stage 3, CKD Stage 4, Gout, CAD/Dyslipidemia, NAFLD, Osteoporosis | Triggers clinical knowledge graph restrictions and GNN multi-hop edge activations |
| | `allergies` | Array[String] | Peanuts, Dairy/Lactose, Gluten, Soy, Tree Nuts, Mustard, Sesame, Eggs, Fish, Shellfish | Strict zero-tolerance hard exclusion filter before GNN ranking |
| **Preferences & Diet** | `diet_type` | Enum | Vegetarian, Vegan, Eggetarian, Non-Vegetarian, Jain (no root veg) | Categorical food filtering |
| | `food_likes` | Array[String] | Free-text / Tag selector | Positive bias score in candidate ranking |
| | `food_dislikes` | Array[String] | Free-text / Tag selector | Negative bias score / hard suppression in meal selection |
| **Socio-Economic** | `location` (State) | Enum | Tamil Nadu, Maharashtra, Punjab, Gujarat, West Bengal, Karnataka, Kerala, Andhra Pradesh, Rajasthan, etc. | Regional Mandi price lookup & regional culinary preference filtering |
| | `month` / Season | Enum | January – December | Mandi seasonal availability tier lookup |
| | `daily_budget` | Float | ₹50 – ₹1,000 / day | SBR cost optimization ceiling ($₹/day$) |
| **Meal Logistics** | `num_meals` | Integer | 3 or 4 meals (Default 4: Breakfast, Lunch, Snack, Dinner) | Caloric and nutrient temporal distribution |
| | `health_goal` | Enum | Glycemic Control, Weight Deficit (10-15%), Renal Protection, Heart Health, Maintenance | BMR-to-TDEE caloric offset and macronutrient ratio weighting |

---

## 6. Mathematical Foundations & User Engine Equations

### 1. Asian-Indian Body Mass Index (BMI) Classification (ICMR/WHO Guidelines)
$$\text{BMI} = \frac{\text{weight (kg)}}{(\text{height (m)})^2}$$
* **Underweight**: $\text{BMI} < 18.5\text{ kg/m}^2$
* **Normal Range**: $18.5 \le \text{BMI} \le 22.9\text{ kg/m}^2$
* **Overweight**: $23.0 \le \text{BMI} \le 24.9\text{ kg/m}^2$
* **Obese**: $\text{BMI} \ge 25.0\text{ kg/m}^2$

### 2. Basal Metabolic Rate (BMR) — Mifflin-St Jeor Formula
$$\text{BMR}_{\text{male}} = (10 \times \text{weight}_{\text{kg}}) + (6.25 \times \text{height}_{\text{cm}}) - (5 \times \text{age}_{\text{years}}) + 5$$
$$\text{BMR}_{\text{female}} = (10 \times \text{weight}_{\text{kg}}) + (6.25 \times \text{height}_{\text{cm}}) - (5 \times \text{age}_{\text{years}}) - 161$$

### 3. Total Daily Energy Expenditure (TDEE) & Clinical Adjustments
$$\text{TDEE}_{\text{raw}} = \text{BMR} \times \text{Activity Multiplier}$$
$$\text{TDEE}_{\text{target}} = \text{TDEE}_{\text{raw}} \times (1 - \delta_{\text{clinical}})$$
* Where $\delta_{\text{clinical}} = 0.12$ (12% safe deficit) if patient is classified as Overweight/Obese with Type 2 Diabetes or NAFLD.

---

## 7. Multi-Source Knowledge Datasets

```
  ┌────────────────────────────────────────────────────────────────────────┐
  │                    DATA FOUNDATION ARCHITECTURE                        │
  ├────────────────────────────┬───────────────────────────────────────────┤
  │ Dataset 1: IFCT 2017       │ 3,200+ raw & cooked Indian foods          │
  │ (ICMR-NIN Hyderabad)       │ 19 macro/micronutrients + GI + cooking    │
  ├────────────────────────────┼───────────────────────────────────────────┤
  │ Dataset 2: ICMR-NIN RDA    │ 3,640 demographic requirement profiles    │
  │ (Dietary Guidelines India) │ Macro & micronutrient reference bounds    │
  ├────────────────────────────┼───────────────────────────────────────────┤
  │ Dataset 3: Clinical Graph  │ 2,870+ validated clinical triplets        │
  │ (RSSDI, CSI, KDIGO, LAI)   │ RESTRICTS, REQUIRES, CONTRAINDICATES      │
  ├────────────────────────────┼───────────────────────────────────────────┤
  │ Dataset 4: Mandi SBR Index │ 19,650+ monthly price & availability entries│
  │ (Agmarknet, Ministry Agri) │ 9 Indian States x 12 Months x Food items  │
  └────────────────────────────┴───────────────────────────────────────────┘
```

---

## 8. Clinical Knowledge Graph & Heterogeneous GNN Architecture

### 1. Heterogeneous Graph Schema & Node Types
* **Node Types**: $\mathcal{V} = \{\text{User}, \text{Condition}, \text{Nutrient}, \text{Food}, \text{Allergen}, \text{Region}\}$
* **Edge Types**: $\mathcal{E} = \{\text{HAS\_CONDITION}, \text{HAS\_ALLERGY}, \text{RESTRICTS}, \text{REQUIRES}, \text{CONTAINS\_NUTRIENT}, \text{CONTRAINDICATES}, \text{BENEFITS\_FROM}, \text{AVAILABLE\_IN}\}$

### 2. Multi-Hop Message Passing Formulation
```
  [User Node u] ───(Hop 0: Gated Attention)───> [Condition c]
                                                        │
                                                        │ (Hop 1: Clinical Modulation)
                                                        ▼
  [Food Node f] <───(Hop 2: Nutrient Aggregation)─── [Nutrient n]
```

* **Hop 0 (User ➔ Condition Aggregation)**:
  $$h_c^{(0)} = \sigma\left(W_u h_u + W_c e_c\right) \odot e_c$$
* **Hop 1 (Condition ➔ Nutrient Message Passing)**:
  $$m_{c \to n} = \begin{cases} -\gamma \cdot W_{\text{restr}} h_c & \text{if edge is } \text{RESTRICTS} \\ +\gamma \cdot W_{\text{req}} h_c & \text{if edge is } \text{REQUIRES} \end{cases}$$
  $$h_n^{(1)} = \text{ReLU}\left(W_n h_n^{(0)} + \sum_{c \in \mathcal{N}(n)} m_{c \to n}\right)$$
* **Hop 2 (Nutrient + Direct Condition ➔ Food Aggregation)**:
  $$h_f^{(2)} = \text{LayerNorm}\left(W_f h_f^{(0)} + \sum_{n \in \mathcal{N}(f)} W_{nf} h_n^{(1)} + \sum_{c \in \mathcal{N}(f)} W_{cf} h_c^{(0)}\right)$$

### 3. Dual-Head Link Prediction & Loss Function
* **Clinical Safety Score**: $\hat{y}_{\text{clin}}(c, f) = \sigma(h_c^T W_{\text{bilinear}} h_f)$
* **Personalized User-Food Score**: $\hat{y}_{\text{pers}}(u, f) = \text{CosineSimilarity}(h_u, h_f)$
* **Margin Ranking Loss**:
  $$\mathcal{L}_{\text{total}} = 0.7 \cdot \max(0, \gamma - \hat{y}_{\text{clin}}(c, f^+) + \hat{y}_{\text{clin}}(c, f^-)) + 0.3 \cdot \max(0, \gamma - \hat{y}_{\text{pers}}(u, f^+) + \hat{y}_{\text{pers}}(u, f^-))$$

---

## 9. Seasonal–Budget–Replacement (SBR) Optimization Engine

### 1. S — Seasonal Filter
Filters food ingredients by local Mandi availability index ($\text{Availability} \in \{\text{High}, \text{Medium}\}$). Off-season produce with inflated transport costs is suppressed.

### 2. B — Budget Constraint Optimization
$$\sum_{m=1}^{4} \text{Cost}(\text{Meal}_m) \le \text{Daily Budget (e.g. ₹250)}$$
Ensures that all 4 meals satisfy daily budget caps while maintaining minimum clinical calorie and protein thresholds.

### 3. R — Latent Cosine Ingredient Replacement
When a user requests an ingredient swap, the engine performs a high-dimensional vector search in the 64-D GNN latent space:
$$\text{Similarity}(f_{\text{orig}}, f_{\text{cand}}) = \frac{h_{f_{\text{orig}}} \cdot h_{f_{\text{cand}}}}{\|h_{f_{\text{orig}}}\| \|h_{f_{\text{cand}}}\|}$$
Subject to:
1. $\text{ClinicalSafety}(f_{\text{cand}}, \text{User Conditions}) = \text{PASS}$
2. $\text{AllergenCheck}(f_{\text{cand}}, \text{User Allergies}) = \text{SAFE}$
3. $\text{Cost}(f_{\text{cand}}) \le \text{Cost}(f_{\text{orig}}) \times 1.15$
4. Macro-nutrient delta within $\pm 15\%$ tolerance.

---

## 10. Temporal 4-Meal Sequence & 7-Day Habit Sequencer

### 1. 4-Meal Daily Caloric Distribution
* 🌅 **Breakfast (25% energy)**: Low GI carbohydrate foundation, probiotic or antioxidant booster, high fiber kickstart.
* ☀️ **Lunch (35% energy)**: Complex staple (millet/whole grain), protein carrier (dal/legume/curry), high-fiber vegetable poriyal/sabzi.
* 🍵 **Evening Snack (10% energy)**: Low-GI seeds/roasted legumes/sprouts, herbal tea/buttermilk, glycemic stabilization.
* 🌙 **Dinner (30% energy)**: Light, easily digestible cereal or soup, steamed vegetables, minimal sodium.

### 2. Temporal Diversity Engine & Repetition Decay
To eliminate food monotony, consumed items are penalized using an exponential memory decay function:
$$\text{Score}_{\text{final}}(f, t) = \text{Score}_{\text{GNN}}(f) - \sum_{k=1}^{M} \lambda \cdot e^{-\alpha \cdot k} \cdot \mathbb{I}(f = f_{t-k})$$
Where:
* $k$: Number of meals since item $f$ was last served
* $\alpha = 0.3$: Memory decay constant
* $\lambda = 40.0$: Monotony penalty coefficient

---

## 11. Real-Time Dynamic Synchronization Architecture

### 1. Reactive State Pattern
* **Immediate Local Updates**: When a user marks a meal as completed, clicks "Replace", or adjusts profile parameters:
  1. Frontend immediately updates local state and recalculates UI gauges (Calories consumed, Remaining budget, Fiber progress).
  2. Background asynchronous `fetch` sends updates to backend SQLite store.
  3. No modal confirms ("Are you sure?"), no intrusive "Success!" toasts.
  4. Visual status transitions (badge color changes, smooth progress bar interpolations).

### 2. Database Schema (Normalized 3-Tier Relational SQLite)
* `users`: Demographic, anthropometric, budget, and calculated metabolic bounds.
* `user_conditions`: Relational many-to-many disease links.
* `user_allergies`: Relational allergy exclusions.
* `meal_plans`: Generated 4-meal and 7-day meal allocations.
* `meal_logs`: Meal completion timestamps, adherence tracking, consumed calories.

---

## 12. Future Clinical Extensions
1. **Continuous Glucose Monitoring (CGM) Integration**: Real-time sensor stream ingestion (via Dexcom/Freestyle Libre APIs) to dynamically calibrate personal glycemic responses to specific millet varieties.
2. **Multi-Omics & Gut Microbiome Profiling**: SCFA (short-chain fatty acid) prediction based on prebiotic fiber fermentation characteristics of traditional Indian pulses.
3. **Wearable Telemetry**: Integration with Google Health Connect / Apple Health for real-time calorie burn adjustment.

---

## 13. Medical Disclaimer & Limitations
> **CRITICAL MEDICAL DISCLAIMER**:  
> ArogyaGraph AI is an academic and technological research platform designed for educational, nutritional modeling, and lifestyle decision-support purposes. It is **NOT** a certified medical device, does not provide medical diagnoses, and does not replace personalized medical advice from a certified clinical dietitian, endocrinologist, or nephrologist. All nutritional recommendations are computed algorithmically from ICMR-NIN and clinical guideline publications. Patients with advanced renal failure, acute cardiac events, or brittle diabetes must consult their physician before making dietary modifications.
