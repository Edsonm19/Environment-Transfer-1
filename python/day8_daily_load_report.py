
# day8_daily_load_report.py

# ============================================================
# DAY 8 — REFRESH CORE WORKFLOW (PYTHON)
# Topic:
# pandas read_csv, select columns, and groupby
#
# Goal:
# Create a daily load report from a CSV.
#
# Instructions:
# - Work from top to bottom
# - Only the setup code is filled in
# - Fill in every spot that says: YOUR CODE HERE
# - Try first, then use the hint
# - Do not skip ahead
# - Send me the first section that breaks
# ============================================================



# ============================================================
# SECTION 0 — PACKAGE SETUP
# ============================================================
# Run this first.
#
# If pandas is not installed, run this in the terminal:
#
# pip install pandas
# ============================================================

# %%

import pandas as pd
from pathlib import Path



# ============================================================
# SECTION 1 — CREATE PRACTICE CSV
# ============================================================
# This part is setup.
# It creates a small CSV file that you will read with pandas.
# Run this section first.
# ============================================================

# %%

data_folder = Path("data/raw")
data_folder.mkdir(parents=True, exist_ok=True)

csv_path = data_folder / "daily_loads.csv"

csv_text = """athlete_name,team,date,day_type,session_type,duration_min,player_load,total_distance_m,hsr_m
Edson Mhlanga,First Team,2026-05-01,MD-3,Training,75,520,6200,420
Edson Mhlanga,First Team,2026-05-02,MD-2,Training,65,460,5400,310
Edson Mhlanga,First Team,2026-05-03,MD-1,Training,45,280,3400,140
Edson Mhlanga,First Team,2026-05-04,MD,Match,90,780,9800,760
Chris Young,First Team,2026-05-01,MD-3,Training,80,610,6900,500
Chris Young,First Team,2026-05-02,MD-2,Training,70,500,5900,360
Chris Young,First Team,2026-05-03,MD-1,Training,40,250,3100,110
Chris Young,First Team,2026-05-04,MD,Match,90,830,10100,820
Marcus Reed,First Team,2026-05-01,MD-3,Training,70,490,5800,390
Marcus Reed,First Team,2026-05-02,MD-2,Training,60,430,5100,290
Marcus Reed,First Team,2026-05-03,MD-1,Lift,45,210,1200,0
Marcus Reed,First Team,2026-05-04,MD,Match,72,690,8200,610
Jalen Price,Academy,2026-05-01,MD-3,Training,65,430,5200,280
Jalen Price,Academy,2026-05-02,MD-2,Training,55,360,4400,220
Jalen Price,Academy,2026-05-03,MD-1,Training,35,190,2600,80
Jalen Price,Academy,2026-05-04,MD,Match,85,690,9100,700
"""

csv_path.write_text(csv_text)

print(f"CSV created at: {csv_path}")



# ============================================================
# SECTION 2 — READ THE CSV
# ============================================================
# TASK:
# Read daily_loads.csv into a pandas DataFrame.
#
# Save it as:
# daily_loads
#
# MEDIUM HINT:
# You already created the file path above as csv_path.
# Pandas has a function for reading CSV files.
# ============================================================

# %%

# YOUR CODE HERE

daily_loads = pd.read_csv(csv_path)

# ============================================================
# SECTION 3 — CHECK THE DATA
# ============================================================
# TASK:
# Print the full DataFrame.
#
# MEDIUM HINT:
# Start by simply asking Python to show the object.
# ============================================================

# %%

# YOUR CODE HERE

print(daily_loads)

# ============================================================
# SECTION 4 — FIRST 5 ROWS
# ============================================================
# TASK:
# Show only the first 5 rows.
#
# MEDIUM HINT:
# DataFrames have a method that lets you preview the top rows.
# ============================================================

# %%

# YOUR CODE HERE

print(daily_loads.head())


# ============================================================
# SECTION 5 — CHECK COLUMN NAMES
# ============================================================
# TASK:
# Print the column names.
#
# MEDIUM HINT:
# Before selecting or grouping, you need to know the exact column names.
# ============================================================

# %%

# YOUR CODE HERE

print(daily_loads.columns)


# ============================================================
# SECTION 6 — SELECT IMPORTANT COLUMNS
# ============================================================
# TASK:
# Return only:
# athlete_name
# date
# day_type
# session_type
# player_load
#
# MEDIUM HINT:
# In pandas, selecting multiple columns uses a list of column names.
# ============================================================

# %%

# YOUR CODE HERE

print(daily_loads[['athlete_name', 'date', 'day_type', 'session_type', 'player_load']])


# ============================================================
# SECTION 7 — FILTER FOR FIRST TEAM
# ============================================================
# TASK:
# Return only rows where team is First Team.
#
# MEDIUM HINT:
# You are keeping rows based on a condition.
# This is similar to WHERE in SQL or filter() in R.
# ============================================================

# %%

# YOUR CODE HERE

First_Team_Loads = daily_loads[daily_loads['team'] == 'First Team']
print(First_Team_Loads)

# ============================================================
# SECTION 8 — FILTER FOR TRAINING ONLY
# ============================================================
# TASK:
# Return only Training sessions.
#
# MEDIUM HINT:
# Same idea as Section 7, but the condition uses session_type.
# ============================================================

# %%

# YOUR CODE HERE

training_loads = daily_loads[daily_loads['session_type'] == 'Training']
print(training_loads)



# ============================================================
# SECTION 9 — FILTER FOR HIGH LOAD SESSIONS
# ============================================================
# TASK:
# Return rows where player_load is 500 or higher.
#
# MEDIUM HINT:
# This is still a row filter, but the condition uses a number.
# ============================================================

# %%

# YOUR CODE HERE

training_loads_high = daily_loads[daily_loads['player_load'] >= 500]
print(training_loads_high)


# ============================================================
# SECTION 10 — CREATE A CALCULATED COLUMN
# ============================================================
# TASK:
# Create a new column called:
# load_per_min
#
# Formula:
# player_load divided by duration_min
#
# MEDIUM HINT:
# In pandas, you can create a new column by assigning a calculation
# to a new column name.
# ============================================================

# %%

# YOUR CODE HERE


daily_loads['load_per_min'] = daily_loads['player_load']/daily_loads['duration_min']
print(daily_loads)




# ============================================================
# SECTION 11 — ROUND THE CALCULATED COLUMN
# ============================================================
# TASK:
# Create load_per_min again, but round it to 2 decimals.
#
# MEDIUM HINT:
# Think about how you would clean up a decimal column for a report.
# ============================================================

# %%

# YOUR CODE HERE
daily_loads['load_per_min'] = daily_loads['load_per_min'].round(2)
print(daily_loads)


# ============================================================
# SECTION 12 — DAILY TEAM SUMMARY
# ============================================================
# TASK:
# Create a daily summary by date.
#
# Return:
# date
# sessions
# total_duration
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# You want one row per date.
# Think about what needs to be counted and what needs to be summed.
# ============================================================

# %%

# YOUR CODE HERE

daily_loads_date = daily_loads.groupby('date').agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'sum'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)



# ============================================================
# SECTION 13 — DAILY SUMMARY BY TEAM
# ============================================================
# TASK:
# Create a daily summary by team and date.
#
# Return:
# team
# date
# sessions
# total_duration
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# The grouping is more specific than date alone.
# ============================================================

# %%

# YOUR CODE HERE


daily_loads_date = daily_loads.groupby(['date', 'team']).agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'sum'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)


# ============================================================
# SECTION 14 — DAILY SUMMARY BY ATHLETE
# ============================================================
# TASK:
# Create a daily report by athlete and date.
#
# Return:
# athlete_name
# date
# sessions
# total_duration
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# Each athlete should have their own daily summary row.
# ============================================================

# %%

# YOUR CODE HERE
daily_loads_date = daily_loads.groupby(['date', 'athlete_name']).agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'sum'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)



# ============================================================
# SECTION 15 — ADD AVERAGE LOAD
# ============================================================
# TASK:
# Create a daily report by athlete and date.
#
# Return:
# athlete_name
# date
# sessions
# total_duration
# total_player_load
# average_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# Most columns are totals.
# One column is an average.
# ============================================================

# %%

# YOUR CODE HERE
daily_loads_date = daily_loads.groupby(['date', 'team']).agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'mean'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)



# ============================================================
# SECTION 16 — FILTER THEN GROUP
# ============================================================
# TASK:
# For First Team only, create a daily report by athlete and date.
#
# Return:
# athlete_name
# date
# sessions
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# First narrow the data.
# Then summarize what remains.
# ============================================================

# %%

# YOUR CODE HERE

daily_loads_first_team = daily_loads[daily_loads['team'] == 'First Team']
daily_loads_date = daily_loads_first_team.groupby(['date', 'athlete_name']).agg(
    sessions=('athlete_name', 'count'),
    total_player_load=('player_load', 'sum'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)



# ============================================================
# SECTION 17 — FINAL DAY 8 REPORT
# ============================================================
# TASK:
# Build the final daily load report.
#
# Return:
# athlete_name
# team
# date
# day_type
# sessions
# total_duration
# total_player_load
# average_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# This combines selecting the right groups and summarizing multiple metrics.
# Be careful with which columns belong in the grouping.
# ============================================================

# %%

# YOUR CODE HERE

daily_loads_date = daily_loads.agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'sum'),
    average_player_load=('player_load', 'mean'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)



# ============================================================
# SECTION 18 — SORT THE FINAL REPORT
# ============================================================
# TASK:
# Repeat Section 17, then sort by:
# team
# athlete_name
# date
#
# MEDIUM HINT:
# Build the report first.
# Then arrange the rows so it is easier to read.
# ============================================================

# %%

# YOUR CODE HERE
daily_loads_date = daily_loads.groupby(['date', 'athlete_name', 'team']).agg(
    sessions=('athlete_name', 'count'),
    total_duration=('duration_min', 'sum'),
    total_player_load=('player_load', 'sum'),
    average_player_load=('player_load', 'mean'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_date)


# ============================================================
# SECTION 19 — EXPORT THE FINAL REPORT
# ============================================================
# TASK:
# Save your final daily report as a CSV.
#
# Save it to:
# data/cleaned/daily_load_report.csv
#
# MEDIUM HINT:
# Create the report first and save it to a variable.
# Then use the pandas method for writing CSV files.
# ============================================================

# %%

cleaned_folder = Path("data/cleaned")
cleaned_folder.mkdir(parents=True, exist_ok=True)

# YOUR CODE HERE

daily_loads_date.to_csv(cleaned_folder / "daily_load_report.csv")



# ============================================================
# SECTION 20 — WRITE YOUR 5 BASE PANDAS TASKS
# ============================================================
# Write 5 clean pandas snippets on your own.
#
# They should cover:
# 1) read_csv
# 2) selecting columns
# 3) filtering rows
# 4) creating a calculated column
# 5) groupby summary
#
# MEDIUM HINT:
# These can be similar to earlier sections,
# but write them intentionally instead of copying.
# ============================================================

# %%
# TASK 1
# YOUR CODE HERE
daily_loads = pd.read_csv("data/raw/daily_loads.csv")
daily_loads = daily_loads[daily_loads['team'] == 'First Team']
print(daily_loads)

# %%
# TASK 2
# YOUR CODE HERE
daily_loads = daily_loads[['date', 'athlete_name', 'player_load', 'duration_min', 'total_distance_m', 'hsr_m']]
print(daily_loads)

# %%
# TASK 3
# YOUR CODE HERE
daily_loads = daily_loads[daily_loads['date'] >= '2022-01-01']
print(daily_loads)

# %%
# TASK 4
# YOUR CODE HERE
daily_loads['load_per_minute'] = daily_loads['player_load'] / daily_loads['duration_min']
print(daily_loads)

# %%
# TASK 5
# YOUR CODE HERE
daily_loads_summary = daily_loads.groupby(['date', 'athlete_name']).agg(
    total_player_load=('player_load', 'sum'),
    total_distance_m=('total_distance_m', 'sum'),
    total_hsr_m=('hsr_m', 'sum')
)
print(daily_loads_summary)



# ============================================================
# SECTION 21 — THINKING QUESTIONS
# ============================================================
# Answer these in comments:
#
# 1) What does read_csv do?
# 2) How do you select multiple columns in pandas?
# 3) How is filtering in pandas similar to WHERE in SQL?
# 4) What does groupby do?
# 5) In sport science, why would a daily load report be useful?
# ============================================================

# YOUR CODE HERE
# 1) read_csv reads a CSV file and converts it into a pandas DataFrame.
# 2) You can select multiple columns in pandas by passing a list of column names to the DataFrame.
# 3) Filtering in pandas is similar to WHERE in SQL because it allows you to specify conditions to select rows.
# 4) groupby is used to split the data into groups based on some criteria, allowing for aggregation and analysis.
# 5) A daily load report is useful in sport science to monitor and manage athlete training loads, helping to prevent injuries and optimize performance.




# ============================================================
# END OF DAY 8 CHECKLIST
# ============================================================
# You are done when:
# [ ] You can read a CSV with pandas
# [ ] You can inspect the DataFrame
# [ ] You can select columns
# [ ] You can filter rows
# [ ] You can create a calculated column
# [ ] You can group by date
# [ ] You can group by athlete and date
# [ ] You can export a cleaned CSV report
# ============================================================# %%

#All code in one
# %%
import pandas as pd
from pathlib import Path

# %%
data_folder = Path("data/raw")
data_folder.mkdir(parents=True, exist_ok=True)

csv_path = data_folder / "daily_loads.csv"

csv_text = """athlete_name,team,date,day_type,session_type,duration_min,player_load,total_distance_m,hsr_m
Edson Mhlanga,First Team,2026-05-01,MD-3,Training,75,520,6200,420
Edson Mhlanga,First Team,2026-05-02,MD-2,Training,65,460,5400,310
Edson Mhlanga,First Team,2026-05-03,MD-1,Training,45,280,3400,140
Edson Mhlanga,First Team,2026-05-04,MD,Match,90,780,9800,760
Chris Young,First Team,2026-05-01,MD-3,Training,80,610,6900,500
Chris Young,First Team,2026-05-02,MD-2,Training,70,500,5900,360
Chris Young,First Team,2026-05-03,MD-1,Training,40,250,3100,110
Chris Young,First Team,2026-05-04,MD,Match,90,830,10100,820
Marcus Reed,First Team,2026-05-01,MD-3,Training,70,490,5800,390
Marcus Reed,First Team,2026-05-02,MD-2,Training,60,430,5100,290
Marcus Reed,First Team,2026-05-03,MD-1,Lift,45,210,1200,0
Marcus Reed,First Team,2026-05-04,MD,Match,72,690,8200,610
Jalen Price,Academy,2026-05-01,MD-3,Training,65,430,5200,280
Jalen Price,Academy,2026-05-02,MD-2,Training,55,360,4400,220
Jalen Price,Academy,2026-05-03,MD-1,Training,35,190,2600,80
Jalen Price,Academy,2026-05-04,MD,Match,85,690,9100,700
"""

csv_path.write_text(csv_text)
print(f"CSV created at: {csv_path}")

# %%
daily_loads = pd.read_csv(csv_path)

# %%
print(daily_loads)

# %%
print(daily_loads.head())

# %%
print(daily_loads.columns)

# %%
print(daily_loads[["athlete_name", "date", "day_type", "session_type", "player_load"]])

# %%
first_team_loads = daily_loads[daily_loads["team"] == "First Team"]
print(first_team_loads)

# %%
training_loads = daily_loads[daily_loads["session_type"] == "Training"]
print(training_loads)

# %%
high_loads = daily_loads[daily_loads["player_load"] >= 500]
print(high_loads)

# %%
daily_loads["load_per_min"] = daily_loads["player_load"] / daily_loads["duration_min"]
print(daily_loads)

# %%
daily_loads["load_per_min"] = daily_loads["load_per_min"].round(2)
print(daily_loads)

# %%
daily_loads_date = daily_loads.groupby("date").agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()
print(daily_loads_date)

# %%
daily_loads_team_date = daily_loads.groupby(["team", "date"]).agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()
print(daily_loads_team_date)

# %%
daily_loads_athlete_date = daily_loads.groupby(["athlete_name", "date"]).agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()
print(daily_loads_athlete_date)

# %%
daily_loads_athlete_date = daily_loads.groupby(["athlete_name", "date"]).agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    average_player_load=("player_load", "mean"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()
print(daily_loads_athlete_date)

# %%
daily_loads_first_team = daily_loads[daily_loads["team"] == "First Team"]

daily_loads_first_team_report = daily_loads_first_team.groupby(["athlete_name", "date"]).agg(
    sessions=("athlete_name", "count"),
    total_player_load=("player_load", "sum"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()

print(daily_loads_first_team_report)

# %%
daily_load_report = daily_loads.groupby(["athlete_name", "team", "date", "day_type"]).agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    average_player_load=("player_load", "mean"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()

print(daily_load_report)

# %%
daily_load_report = daily_loads.groupby(["athlete_name", "team", "date", "day_type"]).agg(
    sessions=("athlete_name", "count"),
    total_duration=("duration_min", "sum"),
    total_player_load=("player_load", "sum"),
    average_player_load=("player_load", "mean"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()

daily_load_report = daily_load_report.sort_values(
    by=["team", "athlete_name", "date"]
)

print(daily_load_report)

# %%
cleaned_folder = Path("data/cleaned")
cleaned_folder.mkdir(parents=True, exist_ok=True)

daily_load_report.to_csv(cleaned_folder / "daily_load_report.csv", index=False)

# %%
daily_loads = pd.read_csv("data/raw/daily_loads.csv")
print(daily_loads)

# %%
selected_loads = daily_loads[[
    "date",
    "athlete_name",
    "player_load",
    "duration_min",
    "total_distance_m",
    "hsr_m"
]]
print(selected_loads)

# %%
first_team_loads = daily_loads[daily_loads["team"] == "First Team"]
print(first_team_loads)

# %%
daily_loads["load_per_minute"] = daily_loads["player_load"] / daily_loads["duration_min"]
print(daily_loads)

# %%
daily_loads_summary = daily_loads.groupby(["date", "athlete_name"]).agg(
    total_player_load=("player_load", "sum"),
    total_distance_m=("total_distance_m", "sum"),
    total_hsr_m=("hsr_m", "sum")
).reset_index()

print(daily_loads_summary)