import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
from roman import fromRoman

teams = pd.read_csv("superbowl.csv")
teams["year"] = pd.to_datetime(teams["Date"]).dt.year
viewers = pd.read_csv("super-bowl-ratings.csv")
df = pd.read_csv("sb.csv", parse_dates=["date"])
pop = pd.read_csv("us-pop.csv", parse_dates=["date"])
pop["population"]=round(pop["population"]/1000, 4)
pop["year"] = pop["date"].dt.year

df["year"] = df["date"].dt.year
df["super_bowl"] = df["super_bowl"].map(
    lambda value: int(value) if str(value).isdigit() else fromRoman(str(value))
)
viewers2 = df.groupby("super_bowl")["avg_viewers_millions"].sum()


merged = pd.merge(teams, viewers2, left_on = "SB", right_on = "super_bowl")
merged = pd.merge(merged, pop, on="year")
merged["pop-percent"] = round(merged["avg_viewers_millions"]/merged["population"],2)*100
sorted = merged.sort_values(by = "avg_viewers_millions", ascending = False)
sorted_percent = merged.sort_values(by = "pop-percent", ascending=False)


# counts the amount of times a winning team appears in the top 10 most watched superbowls
pop_winners = sorted.head(15).groupby("Winner").size()
# print(pop_winners)

pop_winners_percent = sorted_percent.head(15).groupby("Winner").size()
# print(pop_winners_percent)
# plt.figure(figsize=(8, 8))
# plt.pie(
    # pop_winners_percent.values,
    # labels=pop_winners_percent.index,
    # startangle=90
# )
# plt.title("Winners Among the Most-Watched Super Bowls (by percentage)")
# plt.axis("equal")
# plt.show()


# counts the amount of times a losing team appears in the top 10 most watched superbowls
pop_losers = sorted.head(15).groupby("Loser").size()
# print(pop_losers)
pop_losers_percent = sorted_percent.head(15).groupby("Loser").size()
# print(pop_losers_percent)
# plt.figure(figsize=(8, 8))
# plt.pie(
    # pop_losers_percent.values,
    # labels=pop_losers_percent.index,
    # startangle=90
# )
# plt.title("Loser Among the Most-Watched Super Bowls (by percentage)")
# plt.axis("equal")
# plt.show()

# number of times an mvp appears in the most popular superbowls
pop_mvps = sorted.head(15).groupby("MVP").size()
# print(pop_mvps)
pop_mvps_percent = sorted_percent.head(15).groupby("MVP").size()
# print(pop_mvps_percent)

# score difference of the 10 most watched superbowls
sorted["differences"] = sorted["Winner Pts"] - sorted["Loser Pts"]
pop_scores = sorted.head(15).groupby("differences").size()
# print(pop_scores)

sorted_percent["differences"] = sorted_percent["Winner Pts"] - sorted_percent["Loser Pts"]
pop_scores_percent = sorted_percent.head(15).groupby("differences").size()
# print(pop_scores_percent)

# score difference of the 10 least watched superbowls
flop_scores = sorted.tail(15).groupby("differences").size()
# print(flop_scores)

sorted_percent["matchups"] = [
    {winner, loser}
    for winner, loser in zip(sorted_percent["Winner"], sorted_percent["Loser"])
]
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
# print(pop_matchups)

pop_matchups_percent = (
    sorted_percent.head(15)
    .assign(matchup_key=lambda rows: rows["matchups"].map(frozenset))
    .groupby("matchup_key")
    .size()
)
sorted_percent = sorted_percent.sort_values("pop-percent", ascending=True).reset_index(drop=True)
positions = np.arange(len(sorted_percent))

# plt.figure(figsize=(14, 5))
# plt.bar(positions, sorted_percent["differences"], color="#1f4e9c", width=0.7)
# plt.xticks(positions, sorted_percent["year"], rotation=90)
# plt.title("Score Differences from Least to Most Watched Superbowls (by percentage)")
# plt.xlabel("Percentage of US Population")
# plt.ylabel("Score Difference")
# plt.tight_layout()
# plt.show()

# Plotting the score differences of superbowls ordered by viewership
plt.bar(sorted["avg_viewers_millions"], sorted["differences"], color="#1f4e9c")
plt.title("Score Differences of Superbowls, from Least to Most Watched (by millions of viewers)",weight="bold", fontsize=16)
plt.xlabel("Viewership")
plt.ylabel("Score Difference")
plt.show()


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


