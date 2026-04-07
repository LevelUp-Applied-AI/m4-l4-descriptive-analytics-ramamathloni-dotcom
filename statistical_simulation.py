import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from statsmodels.stats.power import TTestIndPower
from scipy import stats
import os

data_path = 'data/student_performance.csv'

def run_tier3_simulation():
    if not os.path.exists(data_path):
        print(f"Error: {data_path} not found.")
        return

    df = pd.read_csv(data_path)
    
    # البحث عن اسم العمود الذي يحتوي كلمة internship بذكاء
    intern_col = None
    for col in df.columns:
        if 'intern' in col.lower():
            intern_col = col
            break
    
    if not intern_col:
        print(f"Current columns in file: {list(df.columns)}")
        print("Error: Could not find a column related to 'internship'.")
        return

    print(f"\n[Using column: '{intern_col}']")
    print("="*50)
    print("   TIER 3: STATISTICAL SIMULATION & POWER ANALYSIS   ")
    print("="*50)

    # 1. Bootstrap
    interns_gpa = df[df[intern_col].astype(str).str.lower().str.contains('yes|true', na=False)]['gpa'].dropna()
    no_interns_gpa = df[df[intern_col].astype(str).str.lower().str.contains('no|false', na=False)]['gpa'].dropna()

    if len(interns_gpa) == 0 or len(no_interns_gpa) == 0:
        print("Error: One of the groups is empty. Check data values.")
        return

    def get_bootstrap_ci(data, n_bootstrap=10000):
        boot_means = []
        for _ in range(n_bootstrap):
            sample = np.random.choice(data, size=len(data), replace=True)
            boot_means.append(np.mean(sample))
        return np.percentile(boot_means, [2.5, 97.5])

    ci_interns = get_bootstrap_ci(interns_gpa)
    ci_no_interns = get_bootstrap_ci(no_interns_gpa)

    print(f"\n1. 95% Bootstrap CI for Interns GPA: {ci_interns[0]:.3f} - {ci_interns[1]:.3f}")
    print(f"   95% Bootstrap CI for Non-Interns GPA: {ci_no_interns[0]:.3f} - {ci_no_interns[1]:.3f}")

    # 2. Power Analysis
    mean1, mean2 = np.mean(interns_gpa), np.mean(no_interns_gpa)
    std1, std2 = np.std(interns_gpa), np.std(no_interns_gpa)
    pooled_std = np.sqrt(((len(interns_gpa)-1)*std1**2 + (len(no_interns_gpa)-1)*std2**2) / (len(interns_gpa) + len(no_interns_gpa) - 2))
    effect_size = abs(mean1 - mean2) / pooled_std

    analysis = TTestIndPower()
    required_n = analysis.solve_power(effect_size=effect_size, alpha=0.05, power=0.8)
    
    print(f"\n2. Observed Effect Size (Cohen's d): {effect_size:.3f}")
    print(f"   Required Sample Size (per group): {int(np.ceil(required_n))}")

    # 3. FPR Simulation
    print("\n3. Running False Positive Rate Simulation...")
    false_positives = 0
    for _ in range(1000):
        g_a = np.random.normal(3.0, 0.5, 50)
        g_b = np.random.normal(3.0, 0.5, 50)
        if stats.ttest_ind(g_a, g_b)[1] < 0.05:
            false_positives += 1
    
    print(f"   Observed False Positive Rate: {false_positives/1000:.3f} (Target: 0.05)")
    print("\n" + "="*50)

if __name__ == "__main__":
    run_tier3_simulation()