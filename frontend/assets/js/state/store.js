/**
 * ArogyaGraph AI - Reactive State Store
 * Implements real-time immediate state synchronization without unnecessary alert popups.
 */

class Store {
  constructor() {
    this.state = {
      activeTab: 'profile',
      userProfile: null,
      calculatedTargets: null,
      currentPlan: null,
      completedItems: new Set(),
      dailyProgress: {
        targetCalories: 2000,
        consumedCalories: 0,
        targetFiber: 35,
        consumedFiber: 0,
        targetSodium: 1500,
        consumedSodium: 0,
        budget: 250,
        spent: 0,
        completedMeals: 0,
      },
      graphData: null,
      isGenerating: false,
    };
    this.listeners = new Set();
  }

  getState() {
    return this.state;
  }

  setState(partialState) {
    this.state = { ...this.state, ...partialState };
    this.notify();
  }

  subscribe(listener) {
    this.listeners.add(listener);
    return () => this.listeners.delete(listener);
  }

  notify() {
    for (const listener of this.listeners) {
      listener(this.state);
    }
  }

  toggleMealItemCompletion(itemId, mealType, calories = 0, cost = 0, fiber = 0, sodium = 0) {
    const isCompleted = this.state.completedItems.has(itemId);
    const newCompleted = new Set(this.state.completedItems);

    if (isCompleted) {
      newCompleted.delete(itemId);
    } else {
      newCompleted.add(itemId);
    }

    const completedCount = newCompleted.size;
    const progress = {
      ...this.state.dailyProgress,
      consumedCalories: Math.max(0, completedCount * 500),
      consumedFiber: Math.max(0, completedCount * 9),
      consumedSodium: Math.max(0, completedCount * 350),
      spent: Math.max(0, completedCount * 52),
      completedMeals: completedCount,
    };

    this.setState({
      completedItems: newCompleted,
      dailyProgress: progress,
    });
  }
}

export const store = new Store();
