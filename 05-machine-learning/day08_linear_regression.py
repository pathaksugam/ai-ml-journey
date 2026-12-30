import numpy as np
import matplotlib.pyplot as plt

from sklearn.linear_model import LinearRegression

X = np.array([[1], [2], [3], [4], [5],
              [6], [7], [8]])

y = np.array([35, 40, 45, 50, 55, 60, 65, 70])

model = LinearRegression()

model.fit(X, y)

prediction = model.predict([[10]])

print("Predicted marks:", prediction[0])

import matplotlib.pyplot as plt

plt.scatter(X, y, color="blue", label="Actual marks")

plt.plot(X, model.predict(X), color="red", label="Regression line")

plt.xlabel("Study Hours")
plt.ylabel("Marks")
plt.title("Study Hours vs Marks")
plt.legend()
plt.grid()

plt.show()

print("Slope:", model.coef_[0])
print("Intercept:", model.intercept_)

from sklearn.metrics import mean_absolute_error

predictions = model.predict(X)

mae = mean_absolute_error(y, predictions)

print("MAE:", mae)

from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y, predictions)

print("MSE:", mse)

from sklearn.metrics import r2_score

r2 = r2_score(y, predictions)

print("R²:", r2)

#some random comments
