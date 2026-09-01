/**
 * ArogyaGraph AI - Client-Side Real-Time Anthropometric Calculations
 */

export function calculateClientBMI(weightKg, heightCm) {
  if (!weightKg || !heightCm || heightCm <= 0) return { bmi: 0, category: 'Unknown' };
  const heightM = heightCm / 100.0;
  const bmi = Number((weightKg / (heightM * heightM)).toFixed(2));

  let category = 'Normal';
  if (bmi < 18.5) category = 'Underweight';
  else if (bmi < 23.0) category = 'Normal (Asia-Pacific)';
  else if (bmi < 25.0) category = 'Overweight (Asia-Pacific)';
  else category = 'Obese (Asia-Pacific)';

  return { bmi, category };
}

export function calculateClientBMR(gender, weightKg, heightCm, age) {
  if (!weightKg || !heightCm || !age) return 0;
  const isMale = (gender || '').toLowerCase().startsWith('m');
  if (isMale) {
    return Math.round(10.0 * weightKg + 6.25 * heightCm - 5.0 * age + 5.0);
  }
  return Math.round(10.0 * weightKg + 6.25 * heightCm - 5.0 * age - 161.0);
}
