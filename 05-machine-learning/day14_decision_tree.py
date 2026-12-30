import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [40, 45, 50, 55, 65, 70, 80, 85, 90, 95],
    "Result": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

print(df)
X = df[["Study_Hours", "Attendance"]]
y = df["Result"]

from sklearn.tree import DecisionTreeClassifier

model = DecisionTreeClassifier(random_state=42)
model.fit(X,y)

new_students = pd.DataFrame({
    "Study_Hours": [2, 5, 8],
    "Attendance": [45, 65, 90]
})

predictions = model.predict(new_students)

print("Predictions:", predictions)

import matplotlib.pyplot as plt
from sklearn.tree import plot_tree

plt.figure(figsize=(12, 8))

plot_tree(
    model,
    feature_names=["Study_Hours", "Attendance"],
    class_names=["Fail", "Pass"],
    filled=True
)

plt.show()