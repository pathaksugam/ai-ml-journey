import numpy as np
from sklearn.preprocessing import MinMaxScaler

data = np.array([
    [2],
    [4],
    [6],
    [8],
    [10]
])

scaler = MinMaxScaler()

scaled_data = scaler.fit_transform(data)

print("Original data:")
print(data)

print("Scaled data:")
print(scaled_data)
from sklearn.preprocessing import StandardScaler

scaler = StandardScaler()

standardized_data = scaler.fit_transform(data)

print(standardized_data)