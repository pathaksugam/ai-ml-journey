import numpy as np

hours = [2, 3, 4, 5, 6, 7, 8, 50]

Q1 = np.percentile(hours, 25)
Q3 = np.percentile(hours, 75)

IQR = Q3 - Q1

lower = Q1 - 1.5 * IQR
upper = Q3 + 1.5 * IQR

print("Q1:", Q1)
print("Q3:", Q3)
print("IQR:", IQR)
print("Lower bound:", lower)
print("Upper bound:", upper)
outliers = [x for x in hours if x < lower or x > upper]
print(outliers)

import matplotlib.pyplot as plt

plt.boxplot(hours)
plt.title("Study Hours Outlier Detection")
plt.ylabel("Study Hours")
plt.grid()
plt.show()
cleaned_hours = np.clip(hours, lower, upper)
print(cleaned_hours)