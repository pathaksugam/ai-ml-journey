import matplotlib.pyplot as plt

days = ["Sun", "Mon", "Tue", "Wed", "Thu"]
hours = [2, 3, 1, 4, 5]

subjects = ["Math", "Physics", "Programming"]
marks = [75, 85, 95]

plt.figure(figsize=(10, 6))

plt.subplot(2, 1, 1)
plt.plot(days, hours, marker="o")
plt.title("Study Hours")

plt.subplot(2, 1, 2)
plt.bar(subjects, marks)
plt.title("Subject Marks")



plt.tight_layout()
plt.show()