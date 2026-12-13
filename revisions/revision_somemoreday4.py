import numpy as np
A = np.array([
    [2, 4, 6],
    [8, 10, 12]
])

B = np.array([1, 2, 3])

# Calculate A + B.
print(A+B)

#  Calculate A * B.
print(A*B)

# Calculate A @ B.
print(A@B)

# Explain the difference between * and @.
# difference between * and @ is that * multiplies separately while @ multiplies by matrix method