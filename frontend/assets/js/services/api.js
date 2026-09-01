/**
 * ArogyaGraph AI - API Client Service
 */

import { ENDPOINTS } from './endpoints.js';

class ApiService {
  static async request(url, options = {}) {
    const headers = {
      'Content-Type': 'application/json',
      ...options.headers,
    };

    try {
      const response = await fetch(url, { ...options, headers });
      if (!response.ok) {
        const errorData = await response.json().catch(() => ({}));
        throw new Error(errorData.detail || `HTTP Error ${response.status}`);
      }
      return await response.json();
    } catch (error) {
      console.error(`API Request Failed: ${url}`, error);
      throw error;
    }
  }

  static async getHealth() {
    return this.request(ENDPOINTS.HEALTH);
  }

  static async calculateProfile(profileData) {
    return this.request(ENDPOINTS.CALCULATE_PROFILE, {
      method: 'POST',
      body: JSON.stringify(profileData),
    });
  }

  static async registerProfile(profileData) {
    return this.request(ENDPOINTS.REGISTER_PROFILE, {
      method: 'POST',
      body: JSON.stringify(profileData),
    });
  }

  static async getConditions() {
    return this.request(ENDPOINTS.CONDITIONS);
  }

  static async getFoods(params = {}) {
    const queryParams = new URLSearchParams();
    if (params.q) queryParams.append('q', params.q);
    if (params.category && params.category !== 'All') queryParams.append('category', params.category);
    if (params.diet_type && params.diet_type !== 'All') queryParams.append('diet_type', params.diet_type);
    if (params.glycemic_index && params.glycemic_index !== 'All') queryParams.append('glycemic_index', params.glycemic_index);
    if (params.page) queryParams.append('page', params.page);
    if (params.page_size) queryParams.append('page_size', params.page_size);

    const url = `${ENDPOINTS.FOODS}?${queryParams.toString()}`;
    return this.request(url);
  }

  static async getFoodCategories() {
    return this.request(`${ENDPOINTS.FOODS}categories`);
  }

  static async getFoodDetails(foodId) {
    return this.request(`${ENDPOINTS.FOODS}${foodId}`);
  }

  static async generateRecommendations(userProfile, planDurationDays = 1) {
    return this.request(ENDPOINTS.RECOMMENDATIONS_GENERATE, {
      method: 'POST',
      body: JSON.stringify({ user_profile: userProfile, plan_duration_days: planDurationDays }),
    });
  }

  static async findReplacement(swapData) {
    return this.request(ENDPOINTS.SBR_REPLACEMENT, {
      method: 'POST',
      body: JSON.stringify(swapData),
    });
  }

  static async getGraphElements() {
    return this.request(ENDPOINTS.GRAPH_ELEMENTS);
  }

  static async toggleMealCompletion(completionData) {
    return this.request(ENDPOINTS.PROGRESS_TOGGLE, {
      method: 'POST',
      body: JSON.stringify(completionData),
    });
  }
}

export default ApiService;
