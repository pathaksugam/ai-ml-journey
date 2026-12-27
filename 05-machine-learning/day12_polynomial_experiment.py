import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([15, 18, 25, 35, 50,
              68, 90, 115, 145, 180])

plt.scatter(X, y, color="blue", label="Actual data")

for degree in [1, 2, 9]:
    poly = PolynomialFeatures(degree=degree)
    X_poly = poly.fit_transform(X)

    model = LinearRegression()
    model.fit(X_poly, y)

    predictions = model.predict(X_poly)

    plt.plot(X, predictions, label=f"Degree {degree}")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Effect of Polynomial Degree")
plt.legend()
plt.grid()
plt.show()