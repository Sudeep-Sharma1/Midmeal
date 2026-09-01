/**
 * ArogyaGraph AI - SBR Substitution Page Controller
 */

import ApiService from '../services/api.js';
import { formatCurrency, formatPercent } from '../utils/formatters.js';

export class SBRPage {
  static init() {
    const swapForm = document.getElementById('sbr-demo-form');
    if (!swapForm) return;

    swapForm.addEventListener('submit', async (e) => {
      e.preventDefault();
      const foodSelect = document.getElementById('sbr-source-food');
      const foodId = foodSelect ? foodSelect.value : 'F001';

      const resultsContainer = document.getElementById('sbr-results-container');
      if (resultsContainer) {
        resultsContainer.innerHTML = '<p style="color: var(--accent-cyan);">🔍 Searching GNN 64-D Latent Space...</p>';
      }

      try {
        const response = await ApiService.findReplacement({
          user_id: 'DEMO',
          current_food_id: foodId,
          meal_type: 'Breakfast',
        });

        if (resultsContainer) {
          resultsContainer.innerHTML = '';
          (response.replacement_options || []).forEach((opt) => {
            const card = document.createElement('div');
            card.className = 'card-glass';
            card.style.marginBottom = '1rem';
            card.innerHTML = `
              <div style="display: flex; justify-content: space-between; align-items: center;">
                <h4 style="color: #FFF; font-size: 1.1rem;">${opt.food_name}</h4>
                <span class="meal-badge" style="background: rgba(0, 230, 118, 0.15); color: var(--accent-emerald);">
                  ${formatPercent(opt.cosine_similarity * 100)} Match
                </span>
              </div>
              <p style="font-size: 0.85rem; color: var(--text-secondary); margin: 0.5rem 0;">${opt.swap_rationale}</p>
              <div style="display: flex; gap: 1rem; font-size: 0.85rem;">
                <div>Cost: <strong>${formatCurrency(opt.cost_inr)}</strong> (${opt.cost_delta_inr < 0 ? 'Save ' : '+'}${formatCurrency(Math.abs(opt.cost_delta_inr))})</div>
                <div>Fiber: <strong>${opt.fiber_g}g</strong></div>
                <div>Protein: <strong>${opt.protein_g}g</strong></div>
              </div>
            `;
            resultsContainer.appendChild(card);
          });
        }
      } catch (err) {
        console.error('SBR Search failed', err);
      }
    });
  }
}
