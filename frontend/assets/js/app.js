/**
 * ArogyaGraph AI - Main Frontend Application Entrypoint
 */

import { NavbarComponent } from './components/navbar.js';
import { ModalController } from './components/modal.js';
import { ProfilePage } from './pages/profile_page.js';
import { FoodExplorerPage } from './pages/food_explorer_page.js';
import { MealPlanPage } from './pages/meal_plan_page.js';
import { SBRPage } from './pages/sbr_page.js';
import { GraphPage } from './pages/graph_page.js';
import { ProgressPage } from './pages/progress_page.js';
import { PresentationPage } from './pages/presentation_page.js';

document.addEventListener('DOMContentLoaded', () => {
  console.log('🌟 ArogyaGraph AI Initializing...');

  // Initialize Components
  NavbarComponent.init();
  ModalController.init();

  // Initialize Pages
  ProfilePage.init();
  FoodExplorerPage.init();
  MealPlanPage.init();
  SBRPage.init();
  GraphPage.init();
  ProgressPage.init();
  PresentationPage.init();

  console.log('✅ ArogyaGraph AI Frontend Ready.');
});
