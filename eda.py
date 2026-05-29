# Import required libraries
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Step 1: Load datasets
matches = pd.read_csv("C:/Users/CHINNARI/Downloads/archive (3)/matches.csv")        # Match-level data
deliveries = pd.read_csv("C:/Users/CHINNARI/Downloads/archive (3)/deliveries.csv")  # Ball-by-ball data
print("dataset loaded")
# Step 2: Check data
print(matches.head())
print(deliveries.head())
# --------------------------------------------------
#  Task 1: Most Winning Teams
# --------------------------------------------------

# Count number of wins for each team
wins = matches['winner'].value_counts()

# Plot graph
plt.figure(figsize=(10,5))
wins.plot(kind='bar')
plt.title("Most Winning IPL Teams")
plt.xlabel("Teams")
plt.ylabel("Number of Wins")
plt.xticks(rotation=45)
plt.savefig("graph5.png")
plt.show()
# --------------------------------------------------
#  Task 2: Top 10 Run Scorers (Batsmen)
# --------------------------------------------------

# Group by batsman and calculate total runs
top_scorers = deliveries.groupby('batsman')['batsman_runs'].sum()

# Sort and take top 10
top_scorers = top_scorers.sort_values(ascending=False).head(10)

# Plot graph
plt.figure(figsize=(10,5))
top_scorers.plot(kind='bar', color='orange')
plt.title("Top 10 IPL Run Scorers")
plt.xlabel("Players")
plt.ylabel("Total Runs")
plt.xticks(rotation=45)
plt.savefig("graph6.png")
plt.show()
# --------------------------------------------------
# ️ Task 3: Stadium Trends
# --------------------------------------------------

# Count matches played in each stadium
stadium = matches['venue'].value_counts().head(10)

# Plot graph
plt.figure(figsize=(10,5))
stadium.plot(kind='bar', color='green')
plt.title("Top Stadiums by Matches Played")
plt.xlabel("Stadium")
plt.ylabel("Number of Matches")
plt.xticks(rotation=45)
plt.savefig("graph7.png")
plt.show()
