/**
 * ArogyaGraph AI - Formatting Utilities
 */

export function formatCurrency(amount) {
  return `₹${Number(amount || 0).toFixed(0)}`;
}

export function formatCalories(kcal) {
  return `${Math.round(kcal || 0)} kcal`;
}

export function formatGrams(g) {
  return `${Number(g || 0).toFixed(1)} g`;
}

export function formatMilligrams(mg) {
  return `${Math.round(mg || 0)} mg`;
}

export function formatPercent(pct) {
  return `${Number(pct || 0).toFixed(1)}%`;
}
