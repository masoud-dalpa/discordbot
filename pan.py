# pandas -> data analytics
import pandas as pd

a = [1, 2, 3]
i = ["x", "y", "z"]

myvar = pd.Series(i, index=["1", "2", "3"])
# print(myvar)

data = {
    "calories": [420, 380, 390],
    "duration": [50, 40, 45]
}

df = pd.DataFrame(data, index=["day1", "day2", "day3"])

# print(df)
# print(df.loc["day1"])

# url
url = r"https://raw.githubusercontent.com/mwaskom/seaborn-data/master/tips.csv"
df1 = pd.read_csv(url)
print(df1.head(3))
print(df1.tail(3))
max = pd.options.display.max_rows = 100
print(max)
