import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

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
df["Total"] = df[subjects].sum(axis = 1)
# 2. Calculate each student's average marks.
df["average"] = df[subjects].mean(axis = 1)
print(df)
# 3. Calculate the class average for each subject.
class_avg = df[subjects].mean(axis = 0)
print("Class average is:")
print(class_avg)
# 4. Find the overall topper.
index = df["Total"].idxmax()
print(df.loc[index])
# 5. Find the highest-scoring subject.
# high = df[[subjects].mean(axis = 0)].idxmax()
# print("Highest scoring subject is: ")
# print(df.loc[high])
# Find the student with the lowest average.
low = df["average"].idxmin()
print("Lowest average student is: ")
print(df.loc[low])

ax = class_avg.plot(kind="bar", color = ["red", "green", "blue"])
ax.set_title("Average marks by subjects")
ax.set_xlabel("subjects")
ax.set_ylabel("average marks")
ax.set_ylim(0,100)
plt.tight_layout()
plt.show()
