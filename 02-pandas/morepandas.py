# import pandas as pd
# data = {
#     "Name": ["Ram", "Sita", "Hari", "Gita"],
#     "Math": [75, 90, None, 85],
#     "Physics": [80, None, 70, 88]
# }

# df = pd.DataFrame(data)

# print(df.isnull())
# print(df.isnull().sum())
# print(df.dropna())
# print(df.fillna(0))
import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi"],
    "Math": [75, 90, 60, 85, 55],
    "Physics": [80, 95, 70, 88, 60],
    "Programming": [85, 92, 65, 90, 58]
}
df = pd.DataFrame(data)
print(df)
print(df.sort_values(by = "Programming"))
print(df.sort_values(by = "Physics", ascending = False))