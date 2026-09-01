/**
 * ArogyaGraph AI - Stat Gauge and Progress Metric Components
 */

export class StatGaugeComponent {
  static renderProgressBar(containerId, label, currentVal, maxVal, unit = '', color = 'var(--accent-cyan)') {
    const container = document.getElementById(containerId);
    if (!container) return;

    const pct = Math.min(100, Math.round((currentVal / Math.max(1, maxVal)) * 100));

    container.innerHTML = `
      <div style="display: flex; justify-content: space-between; font-size: 0.85rem; margin-bottom: 0.35rem;">
        <span style="color: var(--text-secondary);">${label}</span>
        <span style="font-weight: 600; color: #FFF;">${currentVal} / ${maxVal} ${unit}</span>
      </div>
      <div style="height: 8px; background: rgba(255, 255, 255, 0.08); border-radius: 4px; overflow: hidden;">
        <div style="width: ${pct}%; height: 100%; background: ${color}; border-radius: 4px; transition: width 0.3s ease;"></div>
      </div>
    `;
  }
}
