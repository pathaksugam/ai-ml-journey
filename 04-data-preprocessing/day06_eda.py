import numpy as np
import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi", "Mina"],
    "Study_Hours": [4, 7, 2, 5, np.nan, 9],
    "Attendance": [85, 95, 60, 90, 70, 98],
    "Marks": [75, 92, 55, 85, 60, 98]
}

df = pd.DataFrame(data)
print(df.isnull().sum())
med = df["Study_Hours"].median()
print(med)
df["Study_Hours"] = df["Study_Hours"].fillna(med)
print(df)
print(df.isnull())
