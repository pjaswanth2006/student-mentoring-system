import pandas as pd
import numpy as np

# Creating 100 dummy student records
np.random.seed(42)
data = {
    'Attendance': np.random.randint(50, 100, 100),
    'Quiz_Score': np.random.randint(40, 100, 100),
    'Study_Hours': np.random.randint(5, 40, 100),
}
df = pd.DataFrame(data)
# Logic for performance score based on other factors
df['Performance_Score'] = (df['Attendance']*0.3) + (df['Quiz_Score']*0.4) + (df['Study_Hours']*0.8) + np.random.randint(-5, 5, 100)

df.to_csv('student_data.csv', index=False)
print("Dataset 'student_data.csv' created successfully!")