import pandas as pd
import numpy as np
from eda_report import AutomatedEDA

def test_automated_eda():
    # إنشاء بيانات وهمية فيها "بلاوي" (نقص، أنواع مختلفة)
    test_data = pd.DataFrame({
        'numeric': [1, 2, np.nan, 4, 100], # فيها Outlier ونقص
        'text': ['A', 'B', 'C', 'D', 'E'],
        'bool': [True, False, True, False, True]
    })
    
    print("Testing with dirty data...")
    report = AutomatedEDA(test_data, output_dir='test_output')
    report.generate_report()
    print("Test passed: Module handled missing values and mixed types!")

if __name__ == "__main__":
    test_automated_eda()