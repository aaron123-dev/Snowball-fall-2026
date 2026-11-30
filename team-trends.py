import matplotlib.pyplot as plt
import pandas as pd
from roman import fromRoman

teams = pd.read_csv("superbowl.csv")
viewers = pd.read_csv("super-bowl-ratings.csv")
df = pd.read_csv("sb.csv", parse_dates=["date"])

df["year"] = df["date"].dt.year
df["super_bowl"] = df["super_bowl"].map(
    lambda value: int(value) if str(value).isdigit() else fromRoman(str(value))
)
viewers2 = df.groupby("super_bowl")["avg_viewers_millions"].sum()

merged = pd.merge(teams, viewers2, left_on = "SB", right_on = "super_bowl")
sorted = merged.sort_values(by = "avg_viewers_millions", ascending = False)

# counts the amount of times a winning team appears in the top 10 most watched superbowls
pop_winners = sorted.head(10).groupby("Winner").size()
print(pop_winners)

# counts the amount of times a losing team appears in the top 10 most watched superbowls
pop_losers = sorted.head(10).groupby("Loser").size()
print(pop_losers)

# score difference of the 10 most watched superbowls
sorted["differences"] = sorted["Winner Pts"] - sorted["Loser Pts"]
pop_scores = sorted.head(10).groupby("differences").size()
print(pop_scores)

# score difference of the 10 least watched superbowls
flop_scores = sorted.tail(10).groupby("differences").size()
print(flop_scores)

# Plotting the score differences of superbowls ordered by viewership
plt.bar(sorted["avg_viewers_millions"], sorted["differences"], color="#1f4e9c")
plt.title("Score Differences of Superbowls, from most to least watched",weight="bold", fontsize=16, loc="left")
plt.xlabel("Super Bowl")
plt.ylabel("Score Difference")
plt.show()


