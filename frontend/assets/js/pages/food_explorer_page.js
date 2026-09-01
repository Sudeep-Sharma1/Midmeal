/**
 * ArogyaGraph AI - Food Explorer Page Controller
 * Supports keyword live search, category chips, GI filtering, 19-nutrient cards, and detailed modal views.
 */

import ApiService from '../services/api.js';
import { formatCalories, formatGrams, formatMilligrams, formatCurrency } from '../utils/formatters.js';

export class FoodExplorerPage {
  static currentPage = 1;
  static currentCategory = 'All';
  static currentGI = 'All';
  static searchQuery = '';

  static async init() {
    this.bindSearchAndFilters();
    this.loadCategories();
    this.loadFoods();
  }

  static bindSearchAndFilters() {
    const searchInput = document.getElementById('food-search-input');
    if (searchInput) {
      let debounceTimeout = null;
      searchInput.addEventListener('input', (e) => {
        clearTimeout(debounceTimeout);
        debounceTimeout = setTimeout(() => {
          this.searchQuery = e.target.value.trim();
          this.currentPage = 1;
          this.loadFoods();
        }, 300);
      });
    }

    const giFilter = document.getElementById('food-gi-filter');
    if (giFilter) {
      giFilter.addEventListener('change', (e) => {
        this.currentGI = e.target.value;
        this.currentPage = 1;
        this.loadFoods();
      });
    }
  }

  static async loadCategories() {
    const container = document.getElementById('food-category-chips-container');
    if (!container) return;

    try {
      const categories = await ApiService.getFoodCategories();
      container.innerHTML = '<button class="chip-btn selected" data-category="All">All Categories</button>';
      categories.forEach((cat) => {
        const btn = document.createElement('button');
        btn.className = 'chip-btn';
        btn.dataset.category = cat;
        btn.textContent = cat;
        btn.addEventListener('click', () => {
          container.querySelectorAll('.chip-btn').forEach((b) => b.classList.remove('selected'));
          btn.classList.add('selected');
          this.currentCategory = cat;
          this.currentPage = 1;
          this.loadFoods();
        });
        container.appendChild(btn);
      });

      // Bind 'All' button
      container.querySelector('[data-category="All"]').addEventListener('click', (e) => {
        container.querySelectorAll('.chip-btn').forEach((b) => b.classList.remove('selected'));
        e.target.classList.add('selected');
        this.currentCategory = 'All';
        this.currentPage = 1;
        this.loadFoods();
      });
    } catch (err) {
      console.error('Failed to load categories', err);
    }
  }

  static async loadFoods() {
    const gridContainer = document.getElementById('food-grid-container');
    const countEl = document.getElementById('food-results-count');
    if (!gridContainer) return;

    gridContainer.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 2rem; color: var(--accent-cyan);">🔍 Loading IFCT 2017 Food Catalog...</div>';

    try {
      const response = await ApiService.getFoods({
        q: this.searchQuery,
        category: this.currentCategory,
        glycemic_index: this.currentGI,
        page: this.currentPage,
        page_size: 24,
      });

      if (countEl) countEl.textContent = `${response.total_count} items found`;

      if (!response.items || response.items.length === 0) {
        gridContainer.innerHTML = '<div style="grid-column: 1/-1; text-align: center; padding: 3rem; color: var(--text-secondary);">No foods match your search criteria.</div>';
        return;
      }

      gridContainer.innerHTML = '';
      response.items.forEach((food) => {
        const card = document.createElement('div');
        card.className = 'card-glass';
        card.style.display = 'flex';
        card.style.flexDirection = 'column';
        card.style.justifyContent = 'space-between';

        const giColor = food.glycemic_index_category === 'Low' ? 'var(--accent-emerald)' : food.glycemic_index_category === 'Medium' ? 'var(--accent-amber)' : 'var(--accent-rose)';

        card.innerHTML = `
          <div>
            <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 0.5rem;">
              <span class="brand-badge">${food.category}</span>
              <span class="brand-badge" style="background: rgba(255,255,255,0.05); color: ${giColor}; border-color: ${giColor};">
                GI: ${food.glycemic_index_category} ${food.glycemic_index_value ? `(${food.glycemic_index_value})` : ''}
              </span>
            </div>
            <h4 style="color: #FFF; font-size: 1.1rem; margin-bottom: 0.2rem;">${food.name}</h4>
            <div style="font-size: 0.8rem; color: var(--text-secondary); margin-bottom: 0.75rem;">${food.regional_name || ''}</div>
            
            <p style="font-size: 0.8rem; color: var(--text-muted); line-height: 1.4; margin-bottom: 1rem;">
              ${food.suitability_summary || ''}
            </p>
          </div>

          <div>
            <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.4rem; background: rgba(7, 13, 30, 0.6); padding: 0.6rem; border-radius: 8px; font-size: 0.75rem; text-align: center; margin-bottom: 0.75rem;">
              <div>⚡ <strong style="color:#FFF;">${formatCalories(food.calories_kcal)}</strong></div>
              <div>💪 <strong style="color:#FFF;">${formatGrams(food.protein_g)}</strong> P</div>
              <div>🌾 <strong style="color:#FFF;">${formatGrams(food.fiber_g)}</strong> Fib</div>
            </div>

            <div style="display: flex; justify-content: space-between; align-items: center; border-top: 1px solid var(--border-subtle); padding-top: 0.6rem;">
              <span style="font-size: 0.85rem; color: var(--accent-cyan); font-weight: 600;">${formatCurrency(food.cost_per_serving_inr)} / serving</span>
              <button class="btn-secondary view-food-btn" data-food-id="${food.food_id}" style="font-size: 0.75rem; padding: 0.3rem 0.6rem;">
                🔬 Full Nutrients
              </button>
            </div>
          </div>
        `;

        card.querySelector('.view-food-btn').addEventListener('click', () => this.showFoodModal(food.food_id));
        gridContainer.appendChild(card);
      });
    } catch (err) {
      console.error('Failed to load foods', err);
      gridContainer.innerHTML = '<div style="grid-column: 1/-1; text-align: center; color: var(--accent-rose);">Failed to load food items from server.</div>';
    }
  }

  static async showFoodModal(foodId) {
    try {
      const food = await ApiService.getFoodDetails(foodId);
      const modal = document.getElementById('food-detail-modal');
      const content = document.getElementById('food-modal-content');
      if (!modal || !content) return;

      content.innerHTML = `
        <div style="display: flex; justify-content: space-between; align-items: flex-start; margin-bottom: 1rem;">
          <div>
            <span class="brand-badge">${food.category} • ${food.diet_type}</span>
            <h2 style="color: #FFF; font-size: 1.5rem; margin-top: 0.4rem;">${food.name}</h2>
            <div style="color: var(--text-secondary); font-size: 0.9rem;">${food.regional_name || ''}</div>
          </div>
          <button class="btn-secondary modal-close-btn" style="padding: 0.3rem 0.6rem;">✕</button>
        </div>

        <div class="card-glass" style="background: rgba(7, 13, 30, 0.8); margin-bottom: 1rem;">
          <h4 style="color: var(--accent-cyan); margin-bottom: 0.4rem; font-size: 0.95rem;">🩺 Clinical Nutrition Profile & Suitability</h4>
          <p style="font-size: 0.85rem; color: var(--text-secondary); line-height: 1.5;">${food.suitability_summary || 'Standard IFCT 2017 food entry.'}</p>
        </div>

        <h4 style="color: #FFF; margin-bottom: 0.75rem; font-size: 1rem;">📊 19 Nutritional Metrics (per 100g serving)</h4>
        <div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 0.6rem;">
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Energy</div>
            <strong style="color: #FFF;">${food.calories_kcal} kcal</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Protein</div>
            <strong style="color: #FFF;">${food.protein_g} g</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Carbohydrates</div>
            <strong style="color: #FFF;">${food.carbs_g} g</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Fat</div>
            <strong style="color: #FFF;">${food.fat_g} g</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Dietary Fiber</div>
            <strong style="color: var(--accent-emerald);">${food.fiber_g} g</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Sodium (Na)</div>
            <strong style="color: var(--accent-amber);">${food.sodium_mg} mg</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Potassium (K)</div>
            <strong style="color: var(--accent-blue);">${food.potassium_mg} mg</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Phosphorus (P)</div>
            <strong style="color: #FFF;">${food.phosphorus_mg} mg</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Calcium (Ca)</div>
            <strong style="color: var(--accent-cyan);">${food.calcium_mg} mg</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Iron (Fe)</div>
            <strong style="color: #FFF;">${food.iron_mg} mg</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Preparation</div>
            <strong style="color: #FFF;">${food.preparation_style}</strong>
          </div>
          <div style="background: rgba(255, 255, 255, 0.04); padding: 0.6rem; border-radius: 8px;">
            <div style="font-size: 0.75rem; color: var(--text-secondary);">Allergens</div>
            <strong style="color: ${food.allergens ? 'var(--accent-rose)' : 'var(--accent-emerald)'};">${food.allergens || 'None'}</strong>
          </div>
        </div>
      `;

      modal.classList.add('open');
      modal.querySelector('.modal-close-btn').addEventListener('click', () => modal.classList.remove('open'));
    } catch (err) {
      console.error('Failed to load food details modal', err);
    }
  }
}
