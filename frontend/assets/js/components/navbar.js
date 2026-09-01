/**
 * ArogyaGraph AI - Navbar Component Controller
 */

import { store } from '../state/store.js';

export class NavbarComponent {
  static init() {
    const tabButtons = document.querySelectorAll('.nav-tab-btn');
    tabButtons.forEach((btn) => {
      btn.addEventListener('click', () => {
        const targetTab = btn.dataset.tab;
        store.setState({ activeTab: targetTab });
      });
    });

    // Subscribe to state changes to toggle active tabs and views
    store.subscribe((state) => {
      tabButtons.forEach((btn) => {
        btn.classList.toggle('active', btn.dataset.tab === state.activeTab);
      });

      document.querySelectorAll('.view-section').forEach((section) => {
        section.classList.toggle('active', section.id === `view-${state.activeTab}`);
      });
    });
  }
}
