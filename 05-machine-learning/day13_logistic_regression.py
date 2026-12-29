import numpy as np

from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

X = np.array([
    [1], [2], [2.5], [3], [3.5],
    [4], [4.5], [5], [5.5], [6],
    [6.5], [7], [7.5], [8], [8.5],
    [9], [9.5], [10], [11], [12]
])

y = np.array([
    0, 0, 0, 0, 0,
    0, 0, 0, 0, 0,
    1, 1, 1, 1, 1,
    1, 1, 1, 1, 1
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

model = LogisticRegression()

model.fit(X_train, y_train)

predictions = model.predict(X_test)

print("Actual results:", y_test)
print("Predicted results:", predictions)

accuracy = accuracy_score(y_test, predictions)

print("Accuracy:", accuracy)

probabilities = model.predict_proba(X_test)

print(probabilities)

from sklearn.metrics import confusion_matrix

cm = confusion_matrix(y_test, predictions)

print("Confusion Matrix:")
print(cm)

from sklearn.metrics import precision_score, recall_score, f1_score

print("Precision:", precision_score(y_test, predictions))
print("Recall:", recall_score(y_test, predictions))
print("F1 Score:", f1_score(y_test, predictions))