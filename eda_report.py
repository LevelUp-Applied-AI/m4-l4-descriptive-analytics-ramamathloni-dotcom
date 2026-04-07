import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import os

class AutomatedEDA:
    def __init__(self, df, output_dir='output_automated', plot_style='whitegrid'):
        """
        Initialize the Automated EDA tool.
        """
        self.df = df
        self.output_dir = output_dir
        sns.set_style(plot_style)
        os.makedirs(self.output_dir, exist_ok=True)

    def generate_report(self, columns=None):
        """
        Execute the full automated analysis and save results.
        """
        target_df = self.df[columns] if columns else self.df
        
        print(f"\n--- Starting Automated EDA Report ---")
        print(f"Target Directory: {self.output_dir}")
        
        # 1. Profile Data and IQR Outliers
        self._save_data_profile(target_df)
        
        # 2. Visualize Missing Data
        self._plot_missing_data(target_df)
        
        # 3. Generate Distributions for all numeric columns
        numeric_cols = target_df.select_dtypes(include=['number']).columns
        for col in numeric_cols:
            self._plot_distribution(target_df, col)
            
        # 4. Generate Correlation Heatmap
        if len(numeric_cols) > 1:
            self._plot_correlation(target_df)
            
        print(f"--- Report Finished! Check the '{self.output_dir}' folder ---\n")

    def _save_data_profile(self, df):
        """
        Generates a text summary of the data structure and outliers.
        """
        profile_path = os.path.join(self.output_dir, 'data_profile.txt')
        with open(profile_path, 'w', encoding='utf-8') as f:
            f.write("=== DATA PROFILE SUMMARY ===\n")
            f.write(f"Shape: {df.shape[0]} rows, {df.shape[1]} columns\n\n")
            
            f.write("--- Column Types ---\n")
            f.write(str(df.dtypes) + "\n\n")
            
            f.write("--- Missing Values ---\n")
            f.write(str(df.isnull().sum()) + "\n\n")
            
            f.write("--- Outlier Summary (IQR Method) ---\n")
            numeric_cols = df.select_dtypes(include=['number']).columns
            for col in numeric_cols:
                Q1 = df[col].quantile(0.25)
                Q3 = df[col].quantile(0.75)
                IQR = Q3 - Q1
                lower_bound = Q1 - 1.5 * IQR
                upper_bound = Q3 + 1.5 * IQR
                outliers = ((df[col] < lower_bound) | (df[col] > upper_bound)).sum()
                f.write(f" - {col}: Found {outliers} potential outliers\n")

    def _plot_missing_data(self, df):
        plt.figure(figsize=(10, 6))
        sns.heatmap(df.isnull(), cbar=False, cmap='viridis')
        plt.title('Missing Data Heatmap')
        plt.savefig(os.path.join(self.output_dir, 'missing_data_viz.png'))
        plt.close()

    def _plot_distribution(self, df, col):
        plt.figure(figsize=(8, 5))
        sns.histplot(df[col], kde=True, color='skyblue')
        plt.title(f'Distribution of {col}')
        plt.savefig(os.path.join(self.output_dir, f'dist_{col}.png'))
        plt.close()

    def _plot_correlation(self, df):
        plt.figure(figsize=(12, 10))
        corr = df.select_dtypes(include=['number']).corr()
        sns.heatmap(corr, annot=True, cmap='coolwarm', fmt=".2f")
        plt.title('Automated Correlation Heatmap')
        plt.savefig(os.path.join(self.output_dir, 'automated_heatmap.png'))
        plt.close()

# --- Execution Block ---
if __name__ == "__main__":
    try:
        # Path to your dataset
        data_path = 'data/student_performance.csv'
        
        # Check if the file exists before reading
        if os.path.exists(data_path):
            data = pd.read_csv(data_path)
            
            # Instantiate and Run the tool
            my_eda = AutomatedEDA(data, output_dir='output_automated', plot_style='darkgrid')
            my_eda.generate_report()
        else:
            print(f"Error: Dataset file not found at {data_path}")
            
    except Exception as e:
        print(f"An unexpected error occurred: {e}")