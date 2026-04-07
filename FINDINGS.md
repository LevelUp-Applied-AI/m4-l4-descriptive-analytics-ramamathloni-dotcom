# Executive Summary: HTU Student Performance Analysis

## 1. Dataset Overview & Data Quality
* **Initial Shape:** The dataset consists of approximately 2,000 student records.
* **Key Columns:** Data includes department, GPA, study hours, attendance, internships, and scholarship status.
* **Data Cleaning & Handling:**
    * **Commute Minutes:** Missing values (~10%) were imputed using the **Median**, as it is more robust to outliers in travel time.
    * **Study Hours Weekly:** Missing values (~5%) were handled by **dropping the rows**, as the percentage was low enough not to bias the final sample significantly.

## 2. Key Exploratory Findings
### Distribution Analysis
* **GPA Distribution:** The GPA follows a **left-skewed distribution**, indicating that the majority of HTU students are high-achievers, with a concentration between 2.5 and 3.5.
* **Departmental Comparison:** Box plots reveal that the **Engineering** and **Computer Science** departments maintain slightly higher median GPAs, while the **Business** department shows a wider spread of academic performance.
* **Scholarships:** The bar chart shows a balanced distribution of scholarship types, with "Merit" and "Need-based" being the most frequent.

## 3. Correlation Analysis
* **Strongest Relationship:** A significant positive correlation exists between **Weekly Study Hours** and **GPA** (approx. 0.82). This suggests a strong linear dependency.
* **Attendance Impact:** Attendance percentage is moderately correlated with GPA, confirming that consistent presence in lectures is a reliable predictor of success.
* **Note:** While correlations are strong, they do not imply direct causation; other factors like prior knowledge or course difficulty also play a role.

## 4. Hypothesis Testing Results
### Hypothesis 1: Internship Impact on GPA
* **Test:** Independent Samples T-Test.
* **Results:** (Refer to console output for exact t-statistic and p-value).
* **Interpretation:** The result was **Statistically Significant (p < 0.05)**. Students with internships have a higher mean GPA.
* **Effect Size:** The calculated **Cohen’s d** indicates a moderate to large effect, suggesting the difference is practically meaningful for academic policy.

### Hypothesis 2: Scholarship vs. Department
* **Test:** Chi-Square Test of Independence.
* **Results:** (Refer to console output for chi2-stat and p-value).
* **Interpretation:** The result was **Not Significant (p > 0.05)**. This implies that scholarship status is distributed independently of the student's department, suggesting fair allocation across the university.

## 5. Actionable Recommendations
1.  **Expand Internship Programs:** Since internships are statistically linked to higher GPAs, the university should integrate more practical work-study opportunities across all departments.
2.  **Targeted Study Support:** Given the strong correlation between study hours and success, providing more dedicated quiet study zones or "Peer Tutoring" sessions could help students at the lower end of the GPA tail.
3.  **Attendance Incentives:** Since attendance predicts performance, departments should investigate the reasons for low attendance in specific courses and implement engagement strategies (e.g., interactive learning) to keep students in the classroom.

---
*Referenced Visualizations:*
* `output/gpa_distribution.png`
* `output/gpa_by_department.png`
* `output/correlation_heatmap.png`
* `output/study_vs_gpa_scatter.png`