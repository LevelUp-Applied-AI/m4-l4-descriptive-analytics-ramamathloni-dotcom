import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats
import os

def run_tier1_challenges():
    # 1. تحميل البيانات (نفس المسار)
    data_path = 'data/student_performance.csv'
    if not os.path.exists(data_path):
        print("Error: Dataset not found!")
        return
    
    df = pd.read_csv(data_path)
    # تنظيف سريع للـ GPA فقط لضمان دقة الاختبار
    df = df.dropna(subset=['gpa'])

    print("--- Running Tier 1 Challenges ---")

    # --- 2. ANOVA Test ---
    # تقسيم المعدلات حسب كل قسم
    groups = [df[df['department'] == d]['gpa'] for d in df['department'].unique()]
    
    f_stat, p_anova = stats.f_oneway(*groups)
    
    print(f"\n1. ANOVA Result (GPA across Departments):")
    print(f"   F-statistic: {f_stat:.4f}")
    print(f"   p-value: {p_anova:.4e}")
    
    if p_anova < 0.05:
        print("   Result: Statistically Significant. There is a difference in average GPA between departments.")
    else:
        print("   Result: Not Significant. Average GPA is similar across all departments.")

    # --- 3. Violin Plot ---
    plt.figure(figsize=(12, 6))
    sns.violinplot(x='department', y='gpa', data=df, palette='muted', inner='quartile')
    plt.title('GPA Distribution Shape by Department (Violin Plot)\nTier 1 Challenge')
    plt.xticks(rotation=45)
    
    # التأكد من وجود مجلد output
    os.makedirs('output', exist_ok=True)
    plt.savefig('output/gpa_violin_plot_challenge.png')
    plt.close()
    
    print("\n2. Violin Plot saved to 'output/gpa_violin_plot_challenge.png'")
    print("--- Tier 1 Challenges Completed ---")

if __name__ == "__main__":
    run_tier1_challenges()