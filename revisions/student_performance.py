import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi", "Mina"],
    "Math": [75, 90, 60, 85, 55, 95],
    "Physics": [80, 95, 70, 88, 60, 92],
    "Programming": [85, 92, 65, 90, 58, 98]
}

df = pd.DataFrame(data)
print(df)
subjects = ["Math", "Physics", "Programming"]
# 1. Calculate each student's total marks.
df["Total"] = df[subjects].sum(axis=1)
print(df[["Name", "Total"]])
# 2. Calculate each student's average marks.
df["Average"] = df[subjects].mean(axis =1)
print(df[["Name", "Average"]])
# 3. Rank students according to total marks.
print(df.sort_values(by="Total", ascending=False))
# 4. Identify the overall topper.
index = df["Total"].idxmax()
print(df.loc[index])
# 5. Identify the best student in each subject.

# 6. Calculate the class average for each subject.
print("Class averages: ")
print(df[subjects].mean())
# 7. Find students whose average is above 80.
above_80 = df[df["Average"] > 80]
print("Students above whose average is above 80 are: ")
print(above_80[["Name", "Average"]])
# 8. Save the final DataFrame into a new CSV file called student_results.csv.
df.to_csv("revisions/student_results.csv", index=False)