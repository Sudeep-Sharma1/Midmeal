/**
 * ArogyaGraph AI - Evaluator / Teacher Presentation Mode Controller (13 Slides)
 */

export class PresentationPage {
  static currentSlide = 0;
  static slides = [
    { title: "🌟 Project Overview", content: "ArogyaGraph AI: Personalized Multi-Disease Indian Nutrition & Meal Planning System using Hetero-GNN and SBR Optimization." },
    { title: "⚠️ Problem Statement", content: "Commercial apps count calories without cross-disease safety checks or Indian cultural & economic context." },
    { title: "📊 4-Tier Data Foundation", content: "IFCT 2017 (3,216 foods), ICMR RDA (3,640 profiles), Clinical Triplet Graph (2,873 rules), Agmarknet Mandi Prices (19,656 prices)." },
    { title: "👤 Live User Intake Engine", content: "Zero predefined fake data. Real-time Asian-Indian BMI, BMR (Mifflin-St Jeor), and deficit TDEE calculation." },
    { title: "💾 Normalized Relational DB", content: "3-Tier SQLite relational schema decoupling Users, Conditions, Allergies, and Meal Completion logs." },
    { title: "🧠 3-Hop Heterogeneous GNN", content: "Message passing across User -> Condition -> Nutrient -> Food with dual Margin Ranking Loss link prediction heads." },
    { title: "🔄 SBR Optimization Layer", content: "Seasonal filtering via mandi data, daily ₹250 budget optimization, and 1-click latent cosine vector swaps." },
    { title: "🍽️ Temporal 4-Meal Sequence", content: "Glycemic curve smoothing: Breakfast (25%), Lunch (35%), Evening Snack (10%), and Dinner (30%)." },
    { title: "📅 7-Day Habit Diversity", content: "Memory-decay diversity sequencing eliminates food monotony while maintaining 100% clinical compliance." },
    { title: "⚡ Real-Time Reactivity", content: "Immediate state updates upon meal marking, zero intrusive popups, dynamic progress recalculation." },
    { title: "🧪 Multi-Patient Benchmark", content: "100% clinical safety pass rate across Diabetes, Hypertension, and CKD Stages 3-4 profiles." },
    { title: "🔮 Future Extensions", content: "Integration with Continuous Glucose Monitors (CGM telemetry) and gut microbiome metabolomics." },
    { title: "🩺 Medical Disclaimer", content: "Assistive research decision support system; not a certified medical device." },
  ];

  static init() {
    const nextBtn = document.getElementById('slide-next-btn');
    const prevBtn = document.getElementById('slide-prev-btn');

    if (nextBtn) nextBtn.addEventListener('click', () => this.nextSlide());
    if (prevBtn) prevBtn.addEventListener('click', () => this.prevSlide());

    document.addEventListener('keydown', (e) => {
      if (document.getElementById('view-presentation')?.classList.contains('active')) {
        if (e.key === 'ArrowRight') this.nextSlide();
        if (e.key === 'ArrowLeft') this.prevSlide();
      }
    });

    this.renderSlide();
  }

  static nextSlide() {
    if (this.currentSlide < this.slides.length - 1) {
      this.currentSlide++;
      this.renderSlide();
    }
  }

  static prevSlide() {
    if (this.currentSlide > 0) {
      this.currentSlide--;
      this.renderSlide();
    }
  }

  static renderSlide() {
    const slide = this.slides[this.currentSlide];
    const titleEl = document.getElementById('slide-title');
    const contentEl = document.getElementById('slide-content');
    const counterEl = document.getElementById('slide-counter');

    if (titleEl) titleEl.textContent = slide.title;
    if (contentEl) contentEl.textContent = slide.content;
    if (counterEl) counterEl.textContent = `Slide ${this.currentSlide + 1} of ${this.slides.length}`;
  }
}
