import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi", "Mina"],
    "Math": [75, 90, 60, 85, 55, 95],
    "Physics": [80, 95, 70, 88, 60, 92],
    "Programming": [85, 92, 65, 90, 58, 98]
}

df = pd.DataFrame(data)
print(df)
# Display the first three rows.
print(df[:3])
# Display only Name and Physics.
print(df[["Name", "Physics"]])
# Find the number of rows and columns.
print(df.shape)
# Display statistical information.
# print(df[])
# Calculate the average of each subject.
print(df[["Math", "Physics", "Programming"]].mean())
# 6. Find students with Math marks above 80.
print(df[df["Math"] > 80])
# 7. Find students who scored above 80 in both Math and Physics.
print(df[(df["Math"] > 80) & (df["Physics"] > 80)])
# 8. Sort students by Programming marks, highest first.
print(df.sort_values(by = "Programming", ascending=False))
# 9. Find the student with the highest Physics marks.
index = df["Physics"].idxmax()
print(df.loc[index])
# 10. Find the student with the lowest Math marks.
index2 = df["Math"].idxmin()
print(df.loc[index2])

dirty_data = {
    "Name": ["A", "B", "C", "D", "E"],
    "Math": [70, None, 85, 60, 90],
    "Physics": [80, 75, None, 65, 95]
}

dirty_df = pd.DataFrame(dirty_data)
print(dirty_df)

# 11. Find the number of missing values in each column.
print(dirty_df.isna().sum())

# 12. Replace missing Math marks with the Math average.
dirty_df["Math"] = dirty_df["Math"].fillna(dirty_df["Math"].mean())
print(dirty_df)
# 13. Replace missing Physics marks with the Physics average.
dirty_df["Physics"] = dirty_df["Physics"].fillna(dirty_df["Physics"].mean())
print(dirty_df)
# 14. Display the cleaned DataFrame.
print(dirty_df)