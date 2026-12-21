import numpy as np
from sklearn.model_selection import train_test_split

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([35, 40, 45, 50, 55,
              60, 65, 70, 75, 80])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)
print(X_train)
print(X_test)

print(X_train.shape)
print(X_test.shape)