import numpy as np

a = np.array([10, 20, 30, 40, 50])

print(a)
print(a.shape)
print(a.ndim)
print(a.dtype)

a = np.array([2, 4, 6, 8, 10])

print(a + 5)
print(a * 2)
print(a ** 2)
print(np.mean(a))
print(np.sum(a))


temperatures = np.array([
    [25, 27, 29],
    [30, 32, 31],
    [22, 24, 23],
    [28, 29, 30],
    [35, 34, 36]
])
print(np.mean(temperatures[:, 0]))
print(np.mean(temperatures[:, 1]))
print(np.mean(temperatures[:, 2]))
print(np.mean(temperatures[0, :]))
print(np.mean(temperatures[1, :]))
print(np.mean(temperatures[2, :]))
print(np.mean(temperatures[3, :]))
print(np.mean(temperatures[4, :]))
x = np.max(temperatures)
print(x)
sub = (temperatures - 2).astype(int)
print(sub)
f = ((9/5)*(temperatures) + 32).astype(int)
print(f)