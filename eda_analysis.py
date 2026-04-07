"""Lab 4 — Descriptive Analytics: Student Performance EDA

Conduct exploratory data analysis on the student performance dataset.
Produce distribution plots, correlation analysis, hypothesis tests,
and a written findings report.

Usage:
    python eda_analysis.py
"""
import os
import pandas as pd
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from scipy import stats


def load_and_profile(filepath):
    """Load the dataset and generate a data profile report."""
    # Load the dataset
    df = pd.read_csv(filepath)

    # Ensure output directory exists
    if not os.path.exists('output'):
        os.makedirs('output')

    # Generate data profile report
    with open('output/data_profile.txt', 'w') as f:
        f.write("--- HTU Student Performance Data Profile ---\n")
        f.write(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n\n")
        
        f.write("Column Data Types:\n")
        f.write(str(df.dtypes) + "\n\n")
        
        f.write("Missing Values Count:\n")
        missing_count = df.isnull().sum()
        f.write(str(missing_count) + "\n")
        
        f.write("\nMissing Values Percentage:\n")
        f.write(str((missing_count / len(df)) * 100) + "%\n\n")

        f.write("Descriptive Statistics:\n")
        f.write(str(df.describe()) + "\n")

    # Data Cleaning
    df['commute_minutes'] = df['commute_minutes'].fillna(df['commute_minutes'].median())
    df = df.dropna(subset=['study_hours_weekly'])

    return df


def plot_distributions(df):
    """Create distribution plots for key numeric variables."""
    # 1. GPA Distribution
    plt.figure(figsize=(10, 6))
    sns.histplot(df['gpa'], kde=True, color='skyblue')
    plt.title('Distribution of Student GPAs\n(Reveals left-skewed performance)')
    plt.savefig('output/gpa_distribution.png')
    plt.close()

    # 2. GPA by Department
    plt.figure(figsize=(12, 6))
    sns.boxplot(x='department', y='gpa', data=df, palette='Set2')
    plt.title('GPA Variation Across Departments')
    plt.xticks(rotation=45)
    plt.savefig('output/gpa_by_department.png')
    plt.close()

    # 3. Scholarship Counts
    plt.figure(figsize=(10, 6))
    sns.countplot(x='scholarship', data=df, palette='viridis')
    plt.title('Student Distribution by Scholarship Type')
    plt.savefig('output/scholarship_distribution.png')
    plt.close()


def plot_correlations(df):
    """Analyze and visualize relationships between numeric variables."""
    numeric_df = df.select_dtypes(include=[np.number])
    corr_matrix = numeric_df.corr()

    # 1. Annotated Heatmap
    plt.figure(figsize=(10, 8))
    sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=".2f")
    plt.title('Correlation Matrix of Student Performance Metrics')
    plt.savefig('output/correlation_heatmap.png')
    plt.close()

    # 2. Scatter Plot: Study Hours vs GPA
    plt.figure(figsize=(10, 6))
    sns.scatterplot(data=df, x='study_hours_weekly', y='gpa', alpha=0.5)
    plt.title('Relationship Between Weekly Study Hours and GPA')
    plt.savefig('output/study_vs_gpa_scatter.png')
    plt.close()


def run_hypothesis_tests(df):
    """Run statistical tests to validate observed patterns."""
    results = {}
    
    # 1. Hypothesis 1: Internship vs GPA
    internship_yes = df[df['has_internship'] == 'Yes']['gpa']
    internship_no = df[df['has_internship'] == 'No']['gpa']
    
    t_stat, p_val = stats.ttest_ind(internship_yes, internship_no)
    results['internship_ttest'] = {'t_statistic': t_stat, 'p_value': p_val}

    # Calculate Cohen's d
    n1, n2 = len(internship_yes), len(internship_no)
    var1, var2 = internship_yes.var(), internship_no.var()
    pooled_std = np.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))
    cohens_d = (internship_yes.mean() - internship_no.mean()) / pooled_std
    results['internship_ttest']['cohens_d'] = cohens_d

    # 2. Hypothesis 2: Chi-Square
    contingency_table = pd.crosstab(df['scholarship'], df['department'])
    chi2, p_chi2, dof, expected = stats.chi2_contingency(contingency_table)
    results['dept_scholarship_chi2'] = {'chi2_stat': chi2, 'p_value': p_chi2, 'dof': dof}

    # Printing results
    print("\n--- Hypothesis Test Results ---")
    print(f"1. Internship vs GPA T-Test: t={t_stat:.4f}, p={p_val:.4e}")
    if p_val < 0.05:
        print("   Result: Statistically Significant. Internships are linked to higher GPAs.")
    
    print(f"2. Scholarship vs Dept Chi-Square: chi2={chi2:.4f}, p={p_chi2:.4f}")
    if p_chi2 < 0.05:
        print("   Result: Statistically Significant. Scholarship distribution varies by department.")
    else:
        print("   Result: Not Significant. Scholarships are distributed independently.")

    return results


def main():
    """Orchestrate the full EDA pipeline."""
    os.makedirs("output", exist_ok=True)
    data_path = 'data/student_performance.csv'

    print("--- Starting EDA Analysis ---")

    # Step 1
    student_df = load_and_profile(data_path)
    print("Step 1: Data loaded and cleaned.")

    # Step 2
    plot_distributions(student_df)
    print("Step 2: Distribution plots generated.")

    # Step 3
    plot_correlations(student_df)
    print("Step 3: Correlation analysis completed.")

    # Step 4
    test_results = run_hypothesis_tests(student_df)
    print("Step 4: Hypothesis testing completed.")

    print("\nEDA Analysis Complete. All artifacts saved to the 'output/' directory.")


if __name__ == "__main__":
    main()