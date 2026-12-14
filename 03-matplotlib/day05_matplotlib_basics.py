import matplotlib.pyplot as plt
import numpy as np
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
hours = [2, 3, 1, 4, 2, 5, 3]

plt.plot(days,hours)
plt.title("My Weekly Study Hours")
plt.xlabel("Days in week")
plt.ylabel("hours")
plt.plot(days, hours, marker="o", color = "green")
avg = np.mean(hours)
print(avg)
plt.axhline(avg, color = "red", linestyle = "--")
plt.grid()
plt.show()
