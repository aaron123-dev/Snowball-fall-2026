import pandas as pd

# For superbowl.csv:
df = pd.read_csv("superbowl.csv")
df["Date"] = pd.to_datetime(df["Date"], format="%b %d %Y")

# clean the MVP column
df["HOF"] = df["MVP"].str.endswith("+")
df["MVP"] = df["MVP"].str.rstrip("+")
df["MVP"] = df["MVP"].str.replace("MartinRandy", "Martin, Randy")

print(df.head())
print(df.info())
print(df.describe())
print(df.isna().sum())    
df = df.dropna()

df.to_csv("superbowl_clean.csv", index=False)

# For superbowl-ads.csv:
ads = pd.read_csv("superbowl-ads.csv")

ads = ads.drop(columns="index")                            # duplicates row number
ads["brand"] = ads["brand"].replace("Hynudai", "Hyundai")  # typo


print(ads.head())
print(ads.info())
print(ads.isna().sum())   

ads.to_csv("superbowl_ads_clean.csv", index=False)

# For super-bowl-ratings.csv:
ratings = pd.read_csv("super-bowl-ratings.csv", parse_dates=["date"])

ratings = ratings.drop(columns="super_bowl")    # No need, redundant           
ratings["avg_viewers_millions"] = ratings["average_viewers"] / 1_000_000

print(ratings.head())
print(ratings.info())
print(ratings.isna().sum()) 

ratings.to_csv("super_bowl_ratings_clean.csv", index=False)