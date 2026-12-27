import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression
from sklearn.preprocessing import PolynomialFeatures

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8], [9], [10]])

y = np.array([15, 18, 25, 35, 50,
              68, 90, 115, 145, 180])

linear_model = LinearRegression()
linear_model.fit(X, y)

linear_predictions = linear_model.predict(X)

poly = PolynomialFeatures(degree=2)

X_poly = poly.fit_transform(X)

poly_model = LinearRegression()

poly_model.fit(X_poly, y)

poly_predictions = poly_model.predict(X_poly)

plt.scatter(X, y, color="blue", label="Actual data")

plt.plot(X, linear_predictions, color="red", label="Linear Regression")

plt.plot(X, poly_predictions, color="green", label="Polynomial Regression")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Linear vs Polynomial Regression")
plt.legend()
plt.grid()

plt.show()