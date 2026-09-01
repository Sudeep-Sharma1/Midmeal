/**
 * ArogyaGraph AI - Dynamic Nutrition Chart and Donut Meter
 */

export class NutritionChart {
  static renderDonut(canvasElement, targetCal, consumedCal) {
    if (!canvasElement) return;
    const ctx = canvasElement.getContext('2d');
    const width = canvasElement.width;
    const height = canvasElement.height;
    const centerX = width / 2;
    const centerY = height / 2;
    const radius = width * 0.38;

    ctx.clearRect(0, 0, width, height);

    // Background track
    ctx.lineWidth = 14;
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.08)';
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, 0, Math.PI * 2);
    ctx.stroke();

    // Progress arc
    const ratio = Math.min(1.0, consumedCal / Math.max(1, targetCal));
    const startAngle = -Math.PI / 2;
    const endAngle = startAngle + ratio * (Math.PI * 2);

    ctx.strokeStyle = '#00E5FF';
    ctx.shadowBlur = 10;
    ctx.shadowColor = '#00E5FF';
    ctx.beginPath();
    ctx.arc(centerX, centerY, radius, startAngle, endAngle);
    ctx.stroke();

    ctx.shadowBlur = 0;
  }
}
