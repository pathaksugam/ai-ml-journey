import pandas as pd

data = {
    "Study_Hours": [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
    "Attendance": [40, 45, 50, 55, 65, 70, 80, 85, 90, 95],
    "Result": [0, 0, 0, 0, 1, 1, 1, 1, 1, 1]
}

df = pd.DataFrame(data)

X = df[["Study_Hours", "Attendance"]]
y = df["Result"]

print(df)

from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

model.fit(X, y)

new_students = pd.DataFrame({
    "Study_Hours": [2, 5, 8],
    "Attendance": [45, 65, 90]
})

predictions = model.predict(new_students)

print("Predictions:", predictions)

print("Number of trees:", len(model.estimators_))

from sklearn.tree import DecisionTreeClassifier
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

dt_model = DecisionTreeClassifier(random_state=42)

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

dt_model.fit(X, y)
rf_model.fit(X, y)

dt_predictions = dt_model.predict(X)
rf_predictions = rf_model.predict(X)

print("Decision Tree Accuracy:",
      accuracy_score(y, dt_predictions))

print("Random Forest Accuracy:",
      accuracy_score(y, rf_predictions))

for i, tree in enumerate(model.estimators_[:5]):
    prediction = tree.predict(new_students.values)
    print(f"Tree {i+1}:", prediction)

    from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

dt_model = DecisionTreeClassifier(random_state=42)

rf_model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

dt_model.fit(X_train, y_train)
rf_model.fit(X_train, y_train)

dt_predictions = dt_model.predict(X_test)
rf_predictions = rf_model.predict(X_test)

print("Decision Tree Test Accuracy:",
      accuracy_score(y_test, dt_predictions))

print("Random Forest Test Accuracy:",
      accuracy_score(y_test, rf_predictions))

model.fit(X_train, y_train)

model.predict(X_test)