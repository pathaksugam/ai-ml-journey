import numpy as np
from sklearn.preprocessing import MinMaxScaler, StandardScaler

data = np.array([
    [2, 60, 20000],
    [4, 75, 30000],
    [6, 85, 40000],
    [8, 90, 50000],
    [10, 95, 60000]
])

print(data)

scaler = MinMaxScaler()
scaled_data = scaler.fit_transform(data)
print(scaled_data)

scaler1 = StandardScaler()
standarized_data = scaler1.fit_transform(data)
print(standarized_data)



