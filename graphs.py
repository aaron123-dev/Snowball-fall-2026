'''
Graphs I'll be making using the superbowl_ad_csv_clean.py
'''


import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.linear_model import LinearRegression

# Loading the data
df = pd.read_csv("superbowl-ads_cleaned.csv")
# print(df)

#First graph (heatmap)
tags = ["funny", "show_product_quickly", "patriotic", "celebrity", "danger", "animals", "use_sex"]
brand_tags = df.groupby("brand")[tags].mean()

# print(brand_tags.round(2))

sns.heatmap(brand_tags, annot=True, fmt=".2f", cmap="Blues")
plt.title("Superbowl Ads and Brand")
plt.tight_layout()
plt.show()

#Second graph (linear regression of sharing funny ads over the years)

#Displaying the info
yearly = df.groupby("year")["funny"].mean().reset_index()
# print(yearly.shape)
# print(yearly.head())

#Making the plot
plt.figure(figsize = (10,5))
sns.regplot(data=yearly, x="year", y="funny")
plt.title("Regression Plot of Superbowl Ads and Funny")
plt.xlabel("Year")
plt.ylabel("Share of the ads that are funny")
plt.xticks(range(2000, 2021, 2))
plt.ylim([0,1.05])
plt.tight_layout()
plt.show()


#Linear Regression of showing correltations between SuperBowl Ads and how funny they are for each year

x = yearly[["year"]]
y = yearly["funny"]

model = LinearRegression()
model.fit(x, y)

print("Slope:", model.coef_)
print("Intercept:", model.intercept_)
print("R squared:",model.score(x, y))

#Predicting a future year (ie 2025)
future = pd.DataFrame({"year":[2025]})
prediction = model.predict(future)

#my first prediction
print("Predicted share of funny ads in 2025:", round(prediction[0], 2))

'''
Prediction graph
'''

#years to draw the line for
line_years = pd.DataFrame({"year": range(2000, 2026)})
line_values = model.predict(line_years)

plt.figure(figsize = (10,5))

#The data points
plt.scatter(yearly["year"], yearly["funny"], label="Actual share: (2000 - 2020) ")

#Model's line
plt.plot(line_years["year"], line_values, label="Linear Regression")

#2025 prediction
plt.scatter([2025], [prediction[0]], color="red", s= 100, label="Prediction for 2025")

# The real 2025 range from industry estimates, as a vertical bar
plt.vlines(2025, 0.76, 0.85, color="green", linewidth=6, label="Actual 2025 (estimates)")

# Slope and R squared written on the graph
plt.text(2001, 0.1, f"Slope = {model.coef_[0]:.4f}, R² = {model.score(x, y):.2f}")

plt.title("Funny Super Bowl Ads: Trend and 2025 Prediction")
plt.xlabel("Year")
plt.ylabel("Share of ads that are funny")
plt.xlim(1999, 2026)
plt.ylim(0, 1.05)
plt.xticks(range(2000, 2026, 2))
plt.legend(loc = "lower left", bbox_to_anchor = (1.01, 1))
plt.tight_layout()
plt.show()

