# import pandas as pd

# marks = pd.Series([75, 90, 60, 85])

# print(marks)


# data = {
#     "Name": ["Ram", "Sita", "Hari", "Gita"],
#     "Math": [75, 90, 60, 85],
#     "Physics": [80, 95, 70, 88],
#     "Programming": [85, 92, 65, 90]
# }

# df = pd.DataFrame(data)

# print(df)
import pandas as pd

data = {
    "Name": ["Ram", "Sita", "Hari", "Gita", "Ravi"],
    "Math": [75, 90, 60, 85, 55],
    "Physics": [80, 95, 70, 88, 60],
    "Programming": [85, 92, 65, 90, 58]
}

df = pd.DataFrame(data)
print(df)
print(df[["Name", "Programming"]])
print(df[df["Math"] > 70])
print(df[(df["Math"] >=80)&(df["Physics"] >= 80)])
#print(df[1].mean())
print(df[["Math", "Physics", "Programming"]].mean())
print(df.max(axis=0))
index = df["Programming"].idxmax()
print(df.loc[index])