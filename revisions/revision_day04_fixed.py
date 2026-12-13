import numpy as np
marks = np.array([
    [75, 80, 85],
    [60, 70, 65],
    [90, 95, 92],
    [55, 60, 58],
    [85, 88, 90]
])

#Q1. Print the overall average of all 15 marks (one number).
print(marks.mean())

# Q2. Print each student's total, then convert each total into a percentage out of 300.
total = marks.sum(axis = 1)
print(total)
percent  = ((total/300)*100)
print()

# Q3. Print the index of the student with the highest average.
index = total.mean().argmax()
