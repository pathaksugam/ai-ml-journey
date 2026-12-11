import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi"],
    "Math": [75, 90, None, 85, 55],
    "Physics": [80, 95, 70, None, 60],
    "Programming": [85, 92, 65, 90, 58]
}
df = pd.DataFrame(data)
print(df)
df["Math"] = df["Math"].fillna(df["Math"].mean())
print(df)