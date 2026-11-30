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
pop_winners = sorted.head(15).groupby("Winner").size()
# print(pop_winners)

# counts the amount of times a losing team appears in the top 10 most watched superbowls
pop_losers = sorted.head(15).groupby("Loser").size()
# print(pop_losers)

# number of times an mvp appears in the most popular superbowls
pop_mvps = sorted.head(15).groupby("MVP").size()
# print(pop_mvps)

# score difference of the 10 most watched superbowls
sorted["differences"] = sorted["Winner Pts"] - sorted["Loser Pts"]
pop_scores = sorted.head(15).groupby("differences").size()
# print(pop_scores)

# score difference of the 10 least watched superbowls
flop_scores = sorted.tail(15).groupby("differences").size()
# print(flop_scores)

sorted["matchups"] = [
    {winner, loser}
    for winner, loser in zip(sorted["Winner"], sorted["Loser"])
]
pop_matchups = (
    sorted.head(15)
    .assign(matchup_key=lambda rows: rows["matchups"].map(frozenset))
    .groupby("matchup_key")
    .size()
)
print(pop_matchups)

# Plotting the score differences of superbowls ordered by viewership
plt.bar(sorted["avg_viewers_millions"], sorted["differences"], color="#1f4e9c")
plt.title("Score Differences of Superbowls, from least to most watched",weight="bold", fontsize=16, loc="left")
plt.xlabel("Viewership")
plt.ylabel("Score Difference")
# plt.show()

plt.bar(sorted["avg_viewers_millions"], sorted["Loser Pts"], color="#1f4e9c")
plt.title("Losing Scores of Superbowls, from least to most watched",weight="bold", fontsize=16, loc="left")
plt.xlabel("Viewership")
plt.ylabel("Losing Points")
# plt.show()

plt.bar(sorted["avg_viewers_millions"], sorted["Winner Pts"], color="#1f4e9c")
plt.title("Winning Scores of Superbowls, from least to most watched",weight="bold", fontsize=16, loc="left")
plt.xlabel("Viewership")
plt.ylabel("Winning Points")
# plt.show()


