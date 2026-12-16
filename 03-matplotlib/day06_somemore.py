import matplotlib.pyplot as plt

marks = [35, 40, 45, 50, 50, 55, 60, 65,
         65, 70, 70, 75, 80, 85, 90, 95]

plt.hist(marks, bins=10, color="orange", edgecolor = "black")
plt.title("Marks distributions")
plt.xlabel("marks")
plt.ylabel("number of students")
plt.grid(axis='y')
plt.show()