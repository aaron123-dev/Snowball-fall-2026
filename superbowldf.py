import pandas as pd
from roman import fromRoman

# superbowl.csv (games)
df = pd.read_csv("superbowl.csv")
df["Date"] = pd.to_datetime(df["Date"], format="%b %d %Y")

df["HOF"] = df["MVP"].str.endswith("+")
df["MVP"] = df["MVP"].str.rstrip("+")
df["MVP"] = df["MVP"].str.replace("MartinRandy", "Martin, Randy")

print(df.head())
print(df.info())
print(df.describe())
print(df.isna().sum())
df = df.dropna()

df.to_csv("superbowl_clean.csv", index=False)

# superbowl-ads.csv (ads)
ads = pd.read_csv("superbowl-ads.csv")

ads = ads.drop(columns="index")
ads["brand"] = ads["brand"].replace("Hynudai", "Hyundai")

print(ads.head())
print(ads.info())
print(ads.isna().sum())

ads.to_csv("superbowl_ads_clean.csv", index=False)

# sb.csv (viewership)
sb = pd.read_csv("sb.csv", parse_dates=["date"])

print(sb.head(10))
print(sb.info())
print(sb.isna().sum())

sb["super_bowl"] = sb["super_bowl"].map(
    lambda v: int(v) if str(v).isdigit() else fromRoman(str(v))
)

sb = sb.groupby("super_bowl", as_index=False).agg(
    date=("date", "first"),
    avg_viewers_millions=("avg_viewers_millions", "sum"),
)

print(sb.shape)
print(sb.head())

sb.to_csv("sb_clean.csv", index=False)