import pandas as pd

df = pd.read_csv("superbowl.csv")
df["Date"] = pd.to_datetime(df["Date"], format="%b %d %Y")

# Clean the MVP column
df["HOF"] = df["MVP"].str.endswith("+")
df["MVP"] = df["MVP"].str.rstrip("+")
df["MVP"] = df["MVP"].str.replace("MartinRandy", "Martin, Randy")

# Checking data
print(df.head())
print(df.info())
print(df.describe())

# Missing values 
print(df.isna().sum())
df = df.dropna()