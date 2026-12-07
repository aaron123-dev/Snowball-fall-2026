import matplotlib.pyplot as plt
import pandas as pd
from sklearn.linear_model import LinearRegression

sb = pd.read_csv("sb_clean.csv", parse_dates=["date"])
sb["year"] = sb["date"].dt.year

train = sb[(sb["year"] >= 2000) & (sb["year"] <= 2020)]
later = sb[sb["year"] > 2020]

X = train[["year"]]
y = train["avg_viewers_millions"]

model = LinearRegression().fit(X, y)
r2 = model.score(X, y)
slope = model.coef_[0]

future = pd.DataFrame({"year": [2025, 2026]})
predicted = model.predict(future)
actual = later.set_index("year").loc[[2025, 2026], "avg_viewers_millions"]

for year, pred, act in zip(future["year"], predicted, actual):
    print(f"{year}: predicted {pred:.1f}M, actual {act:.1f}M, off by {act - pred:.1f}M")
print(f"Slope = {slope:.2f} million per year, R^2 = {r2:.2f}")

line_years = pd.DataFrame({"year": range(2000, 2027)})

fig, ax = plt.subplots(figsize=(10, 5))
ax.scatter(train["year"], y, color="#a2b5d3", label="Actual: 2000 to 2020")
ax.scatter(later["year"], later["avg_viewers_millions"], color="#a3f7c0", label="Actual: 2021 to 2026")
ax.plot(line_years["year"], model.predict(line_years), color="#a2b5d3", label="Linear regression")
ax.scatter(future["year"], predicted, color="#ffb4ea", s=80, zorder=3, label="Predictions for 2025 and 2026")

ax.set_title("Super Bowl Viewership: Trend and 2025/2026 Prediction", weight="bold", loc="left")
ax.set_xlabel("Year")
ax.set_ylabel("Average viewers (millions)")
ax.text(0.02, 0.05, f"Slope = {slope:.2f}, R² = {r2:.2f}", transform=ax.transAxes)
ax.legend()

plt.tight_layout()
plt.show()