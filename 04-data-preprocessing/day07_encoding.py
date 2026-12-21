import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita"],
    "Department": ["Electronics", "Computer", "Civil", "Electronics"]
}

df = pd.DataFrame(data)

print(df)

encoded = pd.get_dummies(df, columns=["Department"], dtype=int)
print(encoded)