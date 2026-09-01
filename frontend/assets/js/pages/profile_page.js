/**
 * ArogyaGraph AI - Comprehensive 10-Step Onboarding & Real-Time Profile Editing Controller
 */

import { store } from '../state/store.js';
import ApiService from '../services/api.js';
import { calculateClientBMI, calculateClientBMR } from '../utils/calculations.js';

export class ProfilePage {
  static currentStep = 1;
  static totalSteps = 10;
  static activeUserId = null;

  static init() {
    this.bindStepNavigation();
    this.bindLiveCalculations();
    this.bindConditionDynamics();
    this.bindSearchableTags();
    this.bindFormSubmission();
    this.bindLiveProfileEditing();
    this.bindPresets();
  }

  static bindStepNavigation() {
    const nextBtn = document.getElementById('wizard-next-btn');
    const prevBtn = document.getElementById('wizard-prev-btn');

    if (nextBtn) nextBtn.addEventListener('click', () => this.nextStep());
    if (prevBtn) prevBtn.addEventListener('click', () => this.prevStep());

    // Step Indicator clicks
    document.querySelectorAll('.step-indicator-item').forEach((item) => {
      item.addEventListener('click', () => {
        const step = parseInt(item.dataset.step, 10);
        if (step) this.goToStep(step);
      });
    });
  }

  static goToStep(step) {
    if (step < 1 || step > this.totalSteps) return;
    this.currentStep = step;

    // Toggle step containers
    document.querySelectorAll('.wizard-step-panel').forEach((panel) => {
      panel.classList.toggle('active', parseInt(panel.dataset.step, 10) === this.currentStep);
    });

    // Update Indicators
    document.querySelectorAll('.step-indicator-item').forEach((item) => {
      const s = parseInt(item.dataset.step, 10);
      item.classList.toggle('active', s === this.currentStep);
      item.classList.toggle('completed', s < this.currentStep);
    });

    // Update Button Labels
    const nextBtn = document.getElementById('wizard-next-btn');
    const prevBtn = document.getElementById('wizard-prev-btn');
    const submitBtn = document.getElementById('wizard-submit-btn');

    if (prevBtn) prevBtn.style.display = this.currentStep === 1 ? 'none' : 'inline-block';
    if (nextBtn) nextBtn.style.display = this.currentStep === this.totalSteps ? 'none' : 'inline-block';
    if (submitBtn) submitBtn.style.display = this.currentStep === this.totalSteps ? 'inline-block' : 'none';

    // Update Progress Indicator
    const progressEl = document.getElementById('onboarding-progress-text');
    if (progressEl) progressEl.textContent = `Step ${this.currentStep} of ${this.totalSteps}`;
  }

  static nextStep() {
    this.goToStep(this.currentStep + 1);
  }

  static prevStep() {
    this.goToStep(this.currentStep - 1);
  }

  static bindLiveCalculations() {
    const heightInput = document.getElementById('input-height');
    const weightInput = document.getElementById('input-weight');
    const ageInput = document.getElementById('input-age');
    const genderSelect = document.getElementById('input-gender');

    const updateLiveCalculations = () => {
      const h = parseFloat(heightInput.value) || 0;
      const w = parseFloat(weightInput.value) || 0;
      const a = parseInt(ageInput.value, 10) || 0;
      const g = genderSelect.value;

      const { bmi, category } = calculateClientBMI(w, h);
      const bmr = calculateClientBMR(g, w, h, a);

      const bmiDisplay = document.getElementById('live-bmi-display');
      const bmrDisplay = document.getElementById('live-bmr-display');

      if (bmiDisplay) bmiDisplay.textContent = bmi > 0 ? `${bmi} (${category})` : '--';
      if (bmrDisplay) bmrDisplay.textContent = bmr > 0 ? `${bmr} kcal` : '--';
    };

    [heightInput, weightInput, ageInput, genderSelect].forEach((el) => {
      if (el) el.addEventListener('input', updateLiveCalculations);
    });
  }

  static bindConditionDynamics() {
    // Multi-Select Condition chips
    document.querySelectorAll('.condition-chip').forEach((chip) => {
      chip.addEventListener('click', () => {
        chip.classList.toggle('selected');
        this.updateConditionalFields();
      });
    });

    // Allergy chips
    document.querySelectorAll('.allergy-chip').forEach((chip) => {
      chip.addEventListener('click', () => {
        chip.classList.toggle('selected');
      });
    });
  }

  static updateConditionalFields() {
    const selectedConditions = Array.from(document.querySelectorAll('.condition-chip.selected')).map(
      (c) => c.dataset.condition
    );

    // CKD Dynamic Fields
    const ckdField = document.getElementById('conditional-ckd-fields');
    if (ckdField) {
      ckdField.style.display = selectedConditions.includes('CKD') ? 'block' : 'none';
    }

    // Diabetes Dynamic Fields
    const diabField = document.getElementById('conditional-diab-fields');
    if (diabField) {
      diabField.style.display = selectedConditions.includes('Diabetes_Type_2') ? 'block' : 'none';
    }

    // Hypertension Dynamic Fields
    const htnField = document.getElementById('conditional-htn-fields');
    if (htnField) {
      htnField.style.display = selectedConditions.includes('Hypertension') ? 'block' : 'none';
    }
  }

  static bindSearchableTags() {
    const setupTagInput = (inputId, containerId) => {
      const input = document.getElementById(inputId);
      const container = document.getElementById(containerId);
      if (!input || !container) return;

      input.addEventListener('keydown', (e) => {
        if (e.key === 'Enter' || e.key === ',') {
          e.preventDefault();
          const val = input.value.trim().replace(',', '');
          if (val) {
            this.addTag(container, val);
            input.value = '';
          }
        }
      });
    };

    setupTagInput('input-likes-text', 'tags-likes-container');
    setupTagInput('input-dislikes-text', 'tags-dislikes-container');
    setupTagInput('input-avoids-text', 'tags-avoids-container');
  }

  static addTag(container, text) {
    const tag = document.createElement('span');
    tag.className = 'chip-btn selected';
    tag.style.fontSize = '0.8rem';
    tag.style.display = 'inline-flex';
    tag.style.alignItems = 'center';
    tag.style.gap = '0.3rem';
    tag.innerHTML = `${text} <span style="cursor: pointer; font-weight: bold;">&times;</span>`;
    tag.querySelector('span').addEventListener('click', () => tag.remove());
    container.appendChild(tag);
  }

  static bindPresets() {
    document.querySelectorAll('.preset-btn').forEach((btn) => {
      btn.addEventListener('click', () => {
        const preset = btn.dataset.preset;
        if (preset === 'diab_htn') {
          document.getElementById('input-name').value = 'Ramesh Kumar';
          document.getElementById('input-age').value = 47;
          document.getElementById('input-gender').value = 'Male';
          document.getElementById('input-height').value = 165;
          document.getElementById('input-weight').value = 78;
          document.getElementById('input-activity').value = 'Moderate';
          document.getElementById('input-diet').value = 'Vegetarian';
          document.getElementById('input-state').value = 'Tamil Nadu';
          document.getElementById('input-budget').value = 250;

          document.querySelectorAll('.condition-chip').forEach((c) => {
            const cond = c.dataset.condition;
            c.classList.toggle('selected', cond === 'Diabetes_Type_2' || cond === 'Hypertension');
          });

          this.updateConditionalFields();
          const hInput = document.getElementById('input-height');
          if (hInput) hInput.dispatchEvent(new Event('input'));
        }
      });
    });
  }

  static bindFormSubmission() {
    const form = document.getElementById('comprehensive-onboarding-form');
    if (!form) return;

    form.addEventListener('submit', async (e) => {
      e.preventDefault();
      const submitBtn = document.getElementById('wizard-submit-btn');
      submitBtn.textContent = '🧠 Generating Clinical Profile...';
      submitBtn.disabled = true;

      // Extract Conditions with dynamic details
      const conditions = [];
      document.querySelectorAll('.condition-chip.selected').forEach((c) => {
        const condId = c.dataset.condition;
        let severityStage = 'Default';
        const specificMetrics = {};

        if (condId === 'CKD') {
          severityStage = document.getElementById('input-ckd-stage')?.value || 'Stage 3a';
        } else if (condId === 'Diabetes_Type_2') {
          const hba1c = parseFloat(document.getElementById('input-diab-hba1c')?.value);
          if (hba1c) specificMetrics['hba1c'] = hba1c;
        } else if (condId === 'Hypertension') {
          const bp = document.getElementById('input-htn-bp')?.value;
          if (bp) specificMetrics['blood_pressure'] = bp;
        }

        conditions.push({
          condition_id: condId,
          condition_name: c.textContent.trim(),
          severity_stage: severityStage,
          specific_metrics: specificMetrics,
        });
      });

      // Extract Allergies
      const allergies = Array.from(document.querySelectorAll('.allergy-chip.selected')).map(
        (a) => a.dataset.allergy
      );
      const customAllergy = document.getElementById('input-custom-allergy')?.value.trim();
      const customAllergies = customAllergy ? [customAllergy] : [];

      // Extract Food Tags
      const getTags = (containerId) =>
        Array.from(document.getElementById(containerId)?.querySelectorAll('.chip-btn') || []).map((t) =>
          t.textContent.replace('×', '').trim()
        );

      const onboardingPayload = {
        name: document.getElementById('input-name').value.trim() || 'Patient',
        age: parseInt(document.getElementById('input-age').value, 10),
        gender: document.getElementById('input-gender').value,
        height_cm: parseFloat(document.getElementById('input-height').value),
        weight_kg: parseFloat(document.getElementById('input-weight').value),
        activity_level: document.getElementById('input-activity').value,
        exercise_frequency: document.getElementById('input-exercise-freq')?.value || '3-4 days/week',
        daily_steps: parseInt(document.getElementById('input-steps')?.value, 10) || 5000,
        sleep_hours: parseFloat(document.getElementById('input-sleep')?.value) || 7.5,
        conditions: conditions,
        allergies: allergies,
        custom_allergies: customAllergies,
        diet_type: document.getElementById('input-diet').value,
        food_likes: getTags('tags-likes-container'),
        food_dislikes: getTags('tags-dislikes-container'),
        food_avoids: getTags('tags-avoids-container'),
        country: 'India',
        location_state: document.getElementById('input-state').value,
        region_city: document.getElementById('input-city')?.value || 'Chennai',
        current_month: document.getElementById('input-month').value,
        daily_budget_inr: parseFloat(document.getElementById('input-budget').value),
        num_meals: parseInt(document.getElementById('input-num-meals')?.value, 10) || 4,
        breakfast_time: document.getElementById('input-time-breakfast')?.value || '08:30 AM',
        lunch_time: document.getElementById('input-time-lunch')?.value || '01:30 PM',
        snack_time: document.getElementById('input-time-snack')?.value || '05:30 PM',
        dinner_time: document.getElementById('input-time-dinner')?.value || '08:30 PM',
        health_goal: document.getElementById('input-goal')?.value || 'Disease-Focused Nutrition Management',
      };

      try {
        const registered = await ApiService.request('/api/v1/users/onboarding', {
          method: 'POST',
          body: JSON.stringify(onboardingPayload),
        });

        this.activeUserId = registered.user_id;

        // Automatically request 4-meal plan
        const planResponse = await ApiService.generateRecommendations({
          name: registered.name,
          age: registered.age,
          gender: registered.gender,
          height_cm: registered.height_cm,
          weight_kg: registered.weight_kg,
          activity_level: registered.activity_level,
          diet_type: registered.diet_type,
          location_state: registered.location_state,
          current_month: registered.current_month,
          daily_budget_inr: registered.daily_budget_inr,
          conditions: registered.conditions.map((c) => c.condition_id),
          allergies: registered.allergies,
          health_goal: registered.health_goal,
        });

        store.setState({
          userProfile: registered,
          currentPlan: planResponse.daily_plan,
          activeTab: 'plan',
        });

        this.renderActiveProfileCard(registered);
      } catch (err) {
        console.error('Onboarding failed', err);
      } finally {
        submitBtn.textContent = '🚀 Complete Onboarding & Generate Plan';
        submitBtn.disabled = false;
      }
    });
  }

  static bindLiveProfileEditing() {
    const editWeightBtn = document.getElementById('edit-weight-btn');
    if (editWeightBtn) {
      editWeightBtn.addEventListener('click', async () => {
        if (!this.activeUserId) return;
        const newWeight = prompt('Enter updated weight (kg):', '75.0');
        const parsed = parseFloat(newWeight);
        if (parsed && parsed >= 30 && parsed <= 200) {
          try {
            const updated = await ApiService.request(`/api/v1/users/${this.activeUserId}`, {
              method: 'PATCH',
              body: JSON.stringify({ weight_kg: parsed }),
            });
            store.setState({ userProfile: updated });
            this.renderActiveProfileCard(updated);
          } catch (err) {
            console.error('Failed to update weight', err);
          }
        }
      });
    }
  }

  static renderActiveProfileCard(profile) {
    const container = document.getElementById('active-profile-summary-container');
    if (!container) return;

    container.style.display = 'block';
    container.innerHTML = `
      <div class="card-glass" style="border-color: var(--accent-cyan); margin-bottom: 1.5rem;">
        <div style="display: flex; justify-content: space-between; align-items: center;">
          <div>
            <h3 style="color: #FFF; font-size: 1.3rem;">👤 ${profile.name} (${profile.gender}, ${profile.age}y)</h3>
            <p style="font-size: 0.85rem; color: var(--text-secondary);">${profile.location_state} • ₹${profile.daily_budget_inr}/day • ${profile.diet_type}</p>
          </div>
          <button id="edit-weight-btn" class="btn-secondary" style="font-size: 0.8rem; padding: 0.4rem 0.8rem;">
            ✏️ Edit Weight (${profile.weight_kg}kg)
          </button>
        </div>
        <div style="display: grid; grid-template-columns: repeat(4, 1fr); gap: 1rem; margin-top: 1rem;">
          <div style="background: rgba(7, 13, 30, 0.6); padding: 0.75rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">BMI</div>
            <div style="font-weight: 700; color: var(--accent-cyan);">${profile.bmi} (${profile.bmi_category})</div>
          </div>
          <div style="background: rgba(7, 13, 30, 0.6); padding: 0.75rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Energy Target</div>
            <div style="font-weight: 700; color: var(--accent-emerald);">${profile.calorie_target_kcal} kcal</div>
          </div>
          <div style="background: rgba(7, 13, 30, 0.6); padding: 0.75rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Protein Quota</div>
            <div style="font-weight: 700; color: var(--accent-amber);">${profile.protein_target_g} g</div>
          </div>
          <div style="background: rgba(7, 13, 30, 0.6); padding: 0.75rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Sodium Limit</div>
            <div style="font-weight: 700; color: var(--accent-rose);">≤ ${profile.sodium_limit_mg} mg</div>
          </div>
        </div>
      </div>
    `;

    // Re-bind edit button
    this.bindLiveProfileEditing();
  }
}
