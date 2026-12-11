import pandas as pd

df = pd.read_csv("02-pandas/students.csv")

print(df)
print(df.head())
print(df.describe())

print(df[["Name", "Math", "Physics", "Programming"]].max())
print(df["Physics"].mean())
print(df[df["Programming"] > 80])
df["Total"] = df["Math"] + df["Physics"] + df["Programming"]
print(df.sort_values(by= "Total", ascending=False))
index = df["Total"].idxmax()
print(df.loc[index])
