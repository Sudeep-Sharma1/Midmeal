/**
 * ArogyaGraph AI - Meal Card Component Renderer
 */

import { store } from '../state/store.js';
import { formatCalories, formatCurrency, formatGrams, formatMilligrams } from '../utils/formatters.js';

export class MealCardComponent {
  static render(mealItem, isCompleted = false) {
    const card = document.createElement('div');
    card.className = `meal-card ${isCompleted ? 'completed' : ''}`;
    card.id = `meal-item-${mealItem.item_id}`;

    card.innerHTML = `
      <div class="meal-card-header">
        <div>
          <span class="meal-badge">${mealItem.meal_type}</span>
          <h4 style="margin-top: 0.4rem; font-size: 1.1rem; color: #FFF;">${mealItem.food_name}</h4>
        </div>
        <div style="text-align: right;">
          <span style="font-weight: 700; color: var(--accent-cyan);">${formatCurrency(mealItem.cost_inr)}</span>
          <div style="font-size: 0.75rem; color: var(--text-secondary);">${mealItem.portion_g}g serving</div>
        </div>
      </div>
      
      <p style="font-size: 0.85rem; color: var(--text-secondary); line-height: 1.4;">${mealItem.clinical_rationale || ''}</p>

      <div style="display: flex; gap: 1rem; font-size: 0.8rem; color: var(--text-secondary); border-top: 1px solid var(--border-subtle); padding-top: 0.6rem;">
        <div>⚡ <strong>${formatCalories(mealItem.calories_kcal)}</strong></div>
        <div>💪 <strong>${formatGrams(mealItem.protein_g)}</strong> P</div>
        <div>🌾 <strong>${formatGrams(mealItem.fiber_g)}</strong> Fib</div>
        <div>🧂 <strong>${formatMilligrams(mealItem.sodium_mg)}</strong> Na</div>
      </div>

      <div style="display: flex; justify-content: space-between; align-items: center; margin-top: 0.4rem;">
        <label style="display: flex; align-items: center; gap: 0.4rem; font-size: 0.85rem; cursor: pointer;">
          <input type="checkbox" class="meal-complete-cb" ${isCompleted ? 'checked' : ''} data-id="${mealItem.item_id}" data-type="${mealItem.meal_type}" />
          <span>${isCompleted ? 'Completed ✅' : 'Mark Completed'}</span>
        </label>
        <button class="btn-secondary sbr-replace-btn" data-food-id="${mealItem.food_id}" data-meal="${mealItem.meal_type}" style="padding: 0.35rem 0.75rem; font-size: 0.8rem;">
          🔄 Replace
        </button>
      </div>
    `;

    // Completion listener
    const cb = card.querySelector('.meal-complete-cb');
    cb.addEventListener('change', (e) => {
      store.toggleMealItemCompletion(
        mealItem.item_id,
        mealItem.meal_type,
        mealItem.calories_kcal,
        mealItem.cost_inr,
        mealItem.fiber_g,
        mealItem.sodium_mg
      );
    });

    return card;
  }
}
