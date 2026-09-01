/**
 * ArogyaGraph AI - 4-Meal Plan Page Controller
 */

import { store } from '../state/store.js';
import { MealCardComponent } from '../components/meal_card.js';
import { NutritionChart } from '../charts/nutrition_chart.js';
import { StatGaugeComponent } from '../components/stat_gauge.js';
import { formatCurrency, formatCalories } from '../utils/formatters.js';

export class MealPlanPage {
  static init() {
    store.subscribe((state) => {
      if (!state.currentPlan) return;
      this.renderPlan(state.currentPlan, state.completedItems);
      this.renderProgressMetrics(state);
    });
  }

  static renderPlan(plan, completedItems) {
    const timelineContainer = document.getElementById('meal-timeline-container');
    if (!timelineContainer) return;

    timelineContainer.innerHTML = '';

    const allItems = [
      ...(plan.breakfast || []),
      ...(plan.lunch || []),
      ...(plan.evening_snack || []),
      ...(plan.dinner || []),
    ];

    allItems.forEach((item) => {
      const isCompleted = completedItems.has(item.item_id);
      const card = MealCardComponent.render(item, isCompleted);
      timelineContainer.appendChild(card);
    });

    // Update Plan Headers
    const targetCalEl = document.getElementById('plan-target-calories');
    const totalCostEl = document.getElementById('plan-total-cost');
    const savingsEl = document.getElementById('plan-savings');

    if (targetCalEl) targetCalEl.textContent = formatCalories(plan.total_calories_kcal);
    if (totalCostEl) totalCostEl.textContent = formatCurrency(plan.total_cost_inr);
    if (savingsEl) savingsEl.textContent = `Save ${formatCurrency(plan.budget_savings_inr)}`;
  }

  static renderProgressMetrics(state) {
    const donutCanvas = document.getElementById('calorieDonutCanvas');
    const consumed = state.dailyProgress.consumedCalories;
    const target = state.currentPlan ? state.currentPlan.target_calories_kcal : 2000;

    NutritionChart.renderDonut(donutCanvas, target, consumed);

    const donutVal = document.getElementById('donut-val-text');
    if (donutVal) donutVal.textContent = `${consumed}`;

    // Render Progress Bars
    StatGaugeComponent.renderProgressBar(
      'gauge-fiber',
      '🌾 Dietary Fiber',
      state.dailyProgress.consumedFiber,
      35,
      'g',
      'var(--accent-emerald)'
    );

    StatGaugeComponent.renderProgressBar(
      'gauge-sodium',
      '🧂 Sodium Ceiling',
      state.dailyProgress.consumedSodium,
      1500,
      'mg',
      'var(--accent-amber)'
    );

    StatGaugeComponent.renderProgressBar(
      'gauge-budget',
      '💰 Daily Budget',
      state.dailyProgress.spent,
      state.dailyProgress.budget,
      '₹',
      'var(--accent-cyan)'
    );
  }
}
