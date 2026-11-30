'''

Aaron's Code for the CSV file superbowl-ads.csv
This python program will be used for cleaning up the superbowl-ads.csv file

'''

import pandas as pd


#Running the CSV data
df = pd.read_csv('superbowl-ads.csv')
print(df)
print(df.to_string())
print("")

#Checking the CSV's structure
print(df.head())
print("")
print(df.shape)

#Seeing which rows/columns are null
print("")
print(df.isna().any())
print("")

#Changing a typo in one of the rows
print(df["brand"].value_counts())
print("")
df["brand"] = df["brand"].replace("Hynudai", "Hyundai")
print(df["brand"].value_counts())
print("")

#Dropping the unnecessary columns
df_clean = df.drop(columns=["index", "youtube_url"])
print(df_clean.shape)
print(df_clean.columns)
print(df_clean.isna().sum())

#Last confirmation/polishing the data
print(df_clean.dtypes)
print(df_clean["year"].min(), df_clean["year"].max())
print(df_clean.duplicated().sum())
print(df_clean["funny"].unique)

#Producing a new CSV
df_clean.to_csv("superbowl-ads_cleaned.csv", index=False)
check = pd.read_csv("superbowl-ads_cleaned.csv")
print(check.shape)
print(check.columns.tolist())

