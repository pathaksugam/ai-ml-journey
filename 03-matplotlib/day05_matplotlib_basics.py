import matplotlib.pyplot as plt
import numpy as np
days = ["Sun", "Mon", "Tue", "Wed", "Thu", "Fri", "Sat"]
hours = [2, 3, 1, 4, 2, 5, 3]
# 1. Create a line graph.
# 2. Add a title: My Weekly Study Hours.
# 3. Label both axes.
# 4. Add circular markers.
# 5. Enable the grid.
# 6. Display the graph.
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


subjects = ["Math", "Physics", "Programming"]
marks = [75, 85, 95]

# 1. Change the bar color to purple.
# 2. Display the marks above each bar using plt.text().
# 3. Calculate the average marks using NumPy.
# 4. Add a horizontal line showing the average.
avgm = np.mean(marks)

plt.bar(subjects, marks, color = "purple")
plt.axhline(avgm, color = "red", linestyle = "--")
plt.title("Student Marks")
plt.xlabel("Subjects")
plt.ylabel("Marks")
plt.text(0, 75, "75")
plt.text(1, 85, "85")
plt.text(2, 95, "95")
plt.show()
