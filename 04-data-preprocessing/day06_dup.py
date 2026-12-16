import numpy as np
import pandas as pd


data = {
    "Name": ["Ram", "Sita", "Hari", "Ram", "Gita", "Sita"],
    "Study_Hours": [4, 7, 2, 4, 5, 7],
    "Marks": [75, 92, 55, 75, 85, 92]
}

df = pd.DataFrame(data)

print(df)
print(df.duplicated().sum())
print(df[df.duplicated()])
df = df.drop_duplicates()
print(df)