/**
 * ArogyaGraph AI - API Endpoint Constants
 */

const API_BASE = '/api/v1';

export const ENDPOINTS = {
  HEALTH: `${API_BASE}/health`,
  CALCULATE_PROFILE: `${API_BASE}/users/calculate-profile`,
  REGISTER_PROFILE: `${API_BASE}/users/register-profile`,
  FOODS: `${API_BASE}/foods/`,
  CONDITIONS: `${API_BASE}/clinical/conditions`,
  RECOMMENDATIONS_GENERATE: `${API_BASE}/recommendations/generate`,
  SBR_REPLACEMENT: `${API_BASE}/sbr/find-replacement`,
  GRAPH_ELEMENTS: `${API_BASE}/graph/elements`,
  PROGRESS_TOGGLE: `${API_BASE}/progress/toggle-meal`,
};
