import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt
import seaborn as sns

plt.style.use("fivethirtyeight")
sns.set_style("whitegrid")

df_d = pd.read_csv("deliveries.csv")
print(df_d.head())

print(df_d.shape)

print(df_d.columns)

print(df_d.isnull().sum())

print(df_d.info())

print(df_d.describe())

df_m = pd.read_csv("matches.csv")
print(df_m.head())

print(df_m.shape)

print(df_m.columns)

print(df_m.isnull().sum())

print(df_m["city"].fillna("Unkown", inplace = True))

print(df_m["winner"].fillna("Unkown", inplace = True))

print(df_m["method"].fillna("No D/L", inplace = True))

print(df_m.fillna(0, inplace = True))

print(df_m.isnull().sum())

print(df_m.info())

print(df_m.describe())

print(df_m["team1"].value_counts())

print(df_m["team2"].value_counts())

print(df_d["batting_team"].value_counts())

print(df_d["bowling_team"].value_counts())

print(df_m["team1"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_m["team2"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_m["toss_winner"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_m["winner"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_m["team1"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_m["team2"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_m["toss_winner"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_m["winner"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_d["batting_team"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_d["bowling_team"].replace("Rising Pune Supergiants" , "Rising Pune Supergiant" , inplace = True))

print(df_d["batting_team"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_d["bowling_team"].replace("Royal Challengers Bengaluru" , "Royal Challengers Bangalore" , inplace = True))

print(df_m["winner"].value_counts().sort_values(ascending = False))

team_winner = df_m.groupby("winner").count()["id"]

print(team_winner)

print(df_m.groupby("team2").count()["id"] )

team_matches = df_m.groupby("team1").count()["id"] + df_m.groupby("team2").count()["id"] 

print(team_matches)

team_success_rate = (team_winner / team_matches) * 100

print(team_success_rate.sort_values(ascending = False, inplace= True))

def random_colors(no_of_colors):
    return ['#' + ''.join([np.random.choice(list("0123456789ABCDEF")) for _ in range(6)]) for _ in range(no_of_colors)]

print(random_colors(6))

plt.figure(figsize = (12,6))
sns.barplot(x = team_success_rate.index, y = team_success_rate.values, palette = random_colors(len(team_success_rate)))
plt.title("Success Rate of Teams")
plt.xlabel("Teams")
plt.xticks(rotation = 90)
plt.ylabel("Success Rate")
plt.show()

most_titles_win = pd.DataFrame(df_m[df_m["match_type"] == "Final"]["winner"].value_counts().reset_index())
print(most_titles_win)

print(df_m.groupby("season")[["season", "winner"]].tail(1)["winner"].value_counts())

plt.figure(figsize = (12,6))
sns.barplot(x = most_titles_win["winner"], y = most_titles_win["count"], palette = random_colors(len(most_titles_win)))
plt.title("Most Title winner Teams")
plt.xlabel("Teams")
plt.xticks(rotation = 60)
plt.ylabel("Title winner Rate")
plt.show()

top_10_players = pd.DataFrame(df_d.groupby("batter")["batsman_runs"].sum().sort_values(ascending = False).reset_index())[:10]
print(top_10_players)

plt.figure(figsize = (12,6))
sns.barplot(x = top_10_players["batter"], y = top_10_players["batsman_runs"], palette = random_colors(len(top_10_players)))
plt.title("Top 10 most batsman run")
plt.xlabel("Batsman")
plt.xticks(rotation = 60)
plt.ylabel("Most Runs of the batsman")
plt.show()

top_10_best_inning_score = pd.DataFrame(df_d.groupby(["match_id", "batter"])["batsman_runs"].sum().sort_values(ascending = False).reset_index(name = "Inning_Runs"))[:10]
print(top_10_best_inning_score)

batsman_balls_faced = pd.DataFrame(df_d.groupby(["match_id", "batter"])["batsman_runs"].count().sort_values(ascending = False).reset_index(name = "Balls_Faced"))
print(batsman_balls_faced)

top_10_better_performances = pd.merge(top_10_best_inning_score, batsman_balls_faced, how = "inner", on = ["match_id", "batter"])
print(top_10_better_performances)

top_10_better_performances["Strike Rate for Match"] = (top_10_better_performances["Inning_Runs"]/top_10_better_performances["Balls_Faced"])*100
print(top_10_better_performances)

plt.figure(figsize = (12,6))
plt.scatter(top_10_better_performances["batter"], top_10_better_performances["Strike Rate for Match"], label = "Strike Rate for Match", s = 100, alpha = 0.6)
plt.scatter(top_10_better_performances["batter"], top_10_better_performances["Inning_Runs"], label = "Inning_Runs", s = 100, alpha = 0.6)
plt.title("Best Batter Performances in IPL")
plt.xlabel("Batsman")
plt.legend()
plt.xticks(rotation = 60)
plt.ylabel("Strike Rate / Inning Runs")
plt.show()

out_without_runout = df_d[df_d["dismissal_kind"] != "run out"]
print(out_without_runout)

top_10_baller = pd.DataFrame(out_without_runout.groupby("bowler")["dismissal_kind"].count().sort_values(ascending = False).reset_index(name = "Wickets"))[:10]
print(top_10_baller)

print( pd.DataFrame(out_without_runout.groupby("bowler")["is_wicket"].sum().sort_values(ascending = False).reset_index(name = "Wickets"))[:10])

plt.figure(figsize = (12,6))
plt.plot(top_10_baller["bowler"], top_10_baller["Wickets"], marker = 'o', color = "red", ms = 20)
plt.title("Top 10 Bowlers In IPL")
plt.xlabel("Bowler")
plt.xticks(rotation = 60)
plt.ylabel("Bowler Wickets")
plt.show()

top_10_best_bowler_inning_wickets = pd.DataFrame(df_d.groupby(["match_id", "bowler"])["is_wicket"].sum().sort_values(ascending = False).reset_index(name = "Wickets"))[:10]
print(top_10_best_bowler_inning_wickets)

top_10_best_bowler_inning_runs = pd.DataFrame(df_d.groupby(["match_id", "bowler"])["total_runs"].sum().reset_index(name = "Runs"))
print(top_10_best_bowler_inning_runs)

top_10_bowler_performances = pd.merge(top_10_best_bowler_inning_wickets, top_10_best_bowler_inning_runs, how = "inner", on = ["match_id", "bowler"])
print(top_10_bowler_performances)

top_10_bowler_performances["Runs_Per_Wicket"] = np.round(top_10_bowler_performances["Runs"] / top_10_bowler_performances["Wickets"], 0)
print(top_10_bowler_performances)

plt.figure(figsize = (12,6))
plt.scatter(top_10_bowler_performances["bowler"], top_10_bowler_performances["Wickets"], label = "Wickets", s = 100, alpha = 0.6)
plt.plot(top_10_bowler_performances["bowler"], top_10_bowler_performances["Runs_Per_Wicket"], marker = "o", color = "red", label = "Runs_Per_Wicket")
plt.title("Best Bowler Performances in IPL")
plt.xlabel("Bowler")
plt.legend()
plt.xticks(rotation = 60)
plt.ylabel("Wickets / Runs_Per_Wicket")
plt.show()

top_10_cities_match_played = pd.DataFrame(df_m.groupby("city")["city"].count().sort_values(ascending = False).reset_index(name = "count"))[:10]
print(top_10_cities_match_played)

top_10_cities_match_played_1 = df_m["city"].value_counts().sort_values(ascending = False).reset_index(name = "Match_Count")[:10]
print(top_10_cities_match_played_1)

plt.figure(figsize = (8,8))
plt.pie(top_10_cities_match_played_1["Match_Count"], labels = top_10_cities_match_played_1["city"], colors = random_colors(len(top_10_cities_match_played_1))
       , autopct = "%1.1f%%", startangle = 140)
plt.title("Top 10 Cities by Number of Matches")
plt.show()

plt.figure(figsize = (12, 6))
sns.countplot(x = "dismissal_kind", data = df_d, palette = random_colors(len(df_d["dismissal_kind"])))
plt.xticks(rotation = 90)
plt.title("Dismissal_Kind Count")
plt.show()

df_d["fielder"].value_counts()[:10].plot(kind = "bar")
plt.title("Top 10 Fielders")
plt.xlabel("Fielders")
plt.ylabel("No of Catches / Run out")
plt.show()

over_by_over_anaylsis = df_d.groupby("over")[["total_runs", "is_wicket", "extra_runs", "batsman_runs"]].sum()
print(over_by_over_anaylsis)

fig, axes = plt.subplots(2,2, figsize= (14,10))
plt.suptitle("Over By Over Anaylsis")

axes[0,0].plot(over_by_over_anaylsis.index, over_by_over_anaylsis["total_runs"], marker = "o")
axes[0,0].set_title("Total Runs")
axes[0,0].set_xlabel("Overs")
axes[0,0].set_ylabel("Runs")

axes[0,1].plot(over_by_over_anaylsis.index, over_by_over_anaylsis["is_wicket"], marker = "o")
axes[0,1].set_title("Total Wicket")
axes[0,1].set_xlabel("Overs")
axes[0,1].set_ylabel("Wicket")

axes[1,0].plot(over_by_over_anaylsis.index, over_by_over_anaylsis["extra_runs"], marker = "o")
axes[1,0].set_title("Extra Runs")
axes[1,0].set_xlabel("Overs")
axes[1,0].set_ylabel("Runs")

axes[1,1].plot(over_by_over_anaylsis.index, over_by_over_anaylsis["batsman_runs"], marker = "o")
axes[1,1].set_title("Batsman Runs")
axes[1,1].set_xlabel("Overs")
axes[1,1].set_ylabel("Runs")

plt.tight_layout()
plt.show()

df_m["toss_decision"].value_counts().plot(kind = "bar")
plt.title("Most Likely Decision after the Toss Winning")
plt.xlabel("Toss Decision")
plt.ylabel("Count")
plt.xticks(rotation = 45)
plt.tight_layout()
plt.show()