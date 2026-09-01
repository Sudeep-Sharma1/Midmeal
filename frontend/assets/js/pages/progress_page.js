/**
 * ArogyaGraph AI - Progress & Adherence Trends Page Controller
 */

import { store } from '../state/store.js';
import { formatCurrency, formatPercent } from '../utils/formatters.js';

export class ProgressPage {
  static init() {
    store.subscribe((state) => {
      const adherenceEl = document.getElementById('trend-adherence-pct');
      const spentEl = document.getElementById('trend-total-spent');
      const mealsCompletedEl = document.getElementById('trend-meals-count');

      const completed = state.dailyProgress.completedMeals;
      const pct = (completed / 4) * 100;

      if (adherenceEl) adherenceEl.textContent = formatPercent(pct);
      if (spentEl) spentEl.textContent = formatCurrency(state.dailyProgress.spent);
      if (mealsCompletedEl) mealsCompletedEl.textContent = `${completed} / 4 Meals`;
    });
  }
}
