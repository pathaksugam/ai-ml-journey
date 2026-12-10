import numpy as np
students = np.array([
    [75, 80, 85],
    [60, 70, 65],
    [90, 95, 92],
    [55, 60, 58],
    [85, 88, 90]
])
bonus = print(students + 5)
res = print(students.reshape(3, 5))
trans = print(students.T)
avga = print(students.mean(axis=1))
avgb = print(students.mean(axis=0))
suma = print(students.sum(axis=1))

weights = np.array([
    [0.3],
    [0.3],
    [0.4]
])
p = (students @ weights).astype(int)
print(p)
highavg = np.max(p)
print(highavg)
