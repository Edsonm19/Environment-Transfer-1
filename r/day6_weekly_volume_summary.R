# day6_weekly_volume_summary.R

# ============================================================
# DAY 6 — REFRESH CORE WORKFLOW (R)
# Topic:
# dplyr filter, mutate, and summarise basics
#
# Goal:
# Build a weekly volume summary table in R.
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
# If this gives an error saying dplyr is not installed,
# run this in the console:
#
# install.packages("dplyr")
#
# Then run this section again.
# ============================================================
#%%
library(dplyr)



# ============================================================
# SECTION 1 — CREATE PRACTICE DATA
# ============================================================
# This part is setup.
# Run it so you have data to work with.
# ============================================================

#%%
weekly_loads <- data.frame(
  athlete_name = c(
    "Edson Mhlanga", "Edson Mhlanga", "Edson Mhlanga", "Edson Mhlanga",
    "Chris Young", "Chris Young", "Chris Young", "Chris Young",
    "Marcus Reed", "Marcus Reed", "Marcus Reed", "Marcus Reed",
    "Jalen Price", "Jalen Price", "Jalen Price", "Jalen Price"
  ),
  team = c(
    "First Team", "First Team", "First Team", "First Team",
    "First Team", "First Team", "First Team", "First Team",
    "First Team", "First Team", "First Team", "First Team",
    "Academy", "Academy", "Academy", "Academy"
  ),
  week = c(
    2, 2, 2, 2,
    2, 2, 2, 2,
    2, 2, 2, 2,
    2, 2, 2, 2
  ),
  date = c(
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23"
  ),
  day_type = c(
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD"
  ),
  session_type = c(
    "Training", "Training", "Training", "Match",
    "Training", "Training", "Training", "Match",
    "Training", "Training", "Lift", "Match",
    "Training", "Training", "Training", "Match"
  ),
  duration_min = c(
    75, 65, 45, 90,
    80, 70, 40, 90,
    70, 60, 45, 72,
    65, 55, 35, 85
  ),
  player_load = c(
    520, 460, 280, 780,
    610, 500, 250, 830,
    490, 430, 210, 690,
    430, 360, 190, 690
  ),
  total_distance_m = c(
    6200, 5400, 3400, 9800,
    6900, 5900, 3100, 10100,
    5800, 5100, 1200, 8200,
    5200, 4400, 2600, 9100
  ),
  hsr_m = c(
    420, 310, 140, 760,
    500, 360, 110, 820,
    390, 290, 0, 610,
    280, 220, 80, 700
  )
)



# ============================================================
# SECTION 2 — CHECK THE DATA
# ============================================================
# TASK:
# Print the full weekly_loads data frame.
#
# MEDIUM HINT:
# Start by simply asking R to show you the object.
# ============================================================
#%%
# YOUR CODE HERE

print(weekly_loads)



# ============================================================
# SECTION 3 — LOOK AT THE STRUCTURE
# ============================================================
# TASK:
# Check the structure of weekly_loads.
#
# MEDIUM HINT:
# Before summarizing data, it helps to know the column names
# and what type of data each column contains.
# ============================================================
#%%
# YOUR CODE HERE

str(weekly_loads)


# ============================================================
# SECTION 4 — SELECT IMPORTANT COLUMNS
# ============================================================
# TASK:
# Return only these columns:
# athlete_name
# week
# day_type
# session_type
# player_load
#
# MEDIUM HINT:
# In dplyr, there is a verb for choosing columns.
# ============================================================
#%%
# YOUR CODE HERE

library(dplyr)

weekly_loads %>%
  select(athlete_name, week, day_type, session_type, player_load)
print(weekly_loads)



# ============================================================
# SECTION 5 — FILTER FOR FIRST TEAM
# ============================================================
# TASK:
# Return only rows where team is First Team.
#
# MEDIUM HINT:
# You are not changing columns here.
# You are keeping only the rows that match a condition.
# ============================================================
#%%
# YOUR CODE HERE

weekly_loads %>%
filter(team == "First Team") %>%
select(athlete_name, week, day_type, session_type, player_load) %>%
print()


# ============================================================
# SECTION 6 — FILTER FOR TRAINING ONLY
# ============================================================
# TASK:
# Return only Training sessions.
#
# MEDIUM HINT:
# Same idea as Section 5, but this time the condition is based
# on the session type.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
filter(session_type == "Training") %>%
select(athlete_name, week, day_type, session_type, player_load) %>%
print()

# ============================================================
# SECTION 7 — FILTER FOR HIGH LOAD SESSIONS
# ============================================================
# TASK:
# Return rows where player_load is 500 or higher.
#
# MEDIUM HINT:
# This is a row filter, but the condition uses a number.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
filter(player_load >= 500) %>%
select(athlete_name, week, day_type, session_type, player_load) %>%
print()

# ============================================================
# SECTION 9 — ROUND THE CALCULATED COLUMN
# ============================================================
# TASK:
# Repeat Section 8, but round load_per_min to 2 decimals.
#
# MEDIUM HINT:
# You are still creating a new column.
# The only difference is that the calculated value should be cleaner.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
mutate(load_per_min = round(player_load / duration_min, 2)) %>%
select(athlete_name, week, day_type, session_type, player_load, load_per_min) %>%
print()


# ============================================================
# SECTION 10 — CREATE A LOAD CATEGORY
# ============================================================
# TASK:
# Create a new column called load_category.
#
# Rules:
# player_load 700 or higher = High
# player_load 400 to 699 = Moderate
# player_load below 400 = Low
#
# MEDIUM HINT:
# This is similar to CASE WHEN from SQL.
# In R/dplyr, there is a similar helper for multiple conditions.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
mutate(load_category = 
case_when(
  player_load >= 700 ~ "High",
  player_load >= 400 & player_load < 700 ~ "Moderate",
  player_load < 400 ~ "Low"
)) %>%
print()

# ============================================================
# SECTION 11 — SUMMARISE TOTAL PLAYER LOAD
# ============================================================
# TASK:
# Calculate total player load for the whole data frame.
#
# Return:
# total_player_load
#
# MEDIUM HINT:
# You are reducing many rows into one summary value.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
  group_by(athlete_name) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load)
  ) %>%
  print()

# ============================================================
# SECTION 12 — GROUP BY ATHLETE
# ============================================================
# TASK:
# Create a summary by athlete.
#
# Return:
# athlete_name
# sessions
# total_duration
# total_player_load
#
# MEDIUM HINT:
# First decide the group.
# Then decide what numbers should be counted or added up.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
group_by(athlete_name) %>%
mutate (total_duration = sum(duration_min), total_player_load = sum(player_load)) %>%
select(athlete_name, count(sessions), total_duration, total_player_load)
print(weekly_loads)


# ============================================================
# SECTION 13 — GROUP BY ATHLETE AND WEEK
# ============================================================
# TASK:
# Create a weekly summary for each athlete.
#
# Return:
# athlete_name
# week
# sessions
# total_duration
# total_player_load
#
# MEDIUM HINT:
# This is similar to Section 12, but the grouping is more specific.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
group_by(athlete_name, week) %>%
summarise(
  sessions = n(),
  total_duration = sum(duration_min),
  total_player_load = sum(player_load)
) %>%
  print()


# ============================================================
# SECTION 14 — ADD DISTANCE AND HSR
# ============================================================
# TASK:
# Create a weekly volume summary for each athlete.
#
# Return:
# athlete_name
# week
# sessions
# total_duration
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# Volume usually includes more than one metric.
# Think about which columns should be totaled.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
group_by(athlete_name, week) %>%
summarise(
  sessions = n(),
  total_duration = sum(duration_min),
  total_player_load = sum(player_load),
  total_distance_m = sum(total_distance_m),
  total_hsr_m = sum(hsr_m)
) %>%
  print()


# ============================================================
# SECTION 15 — ADD AVERAGES
# ============================================================
# TASK:
# Create a weekly volume summary for each athlete.
#
# Return:
# athlete_name
# week
# sessions
# total_duration
# total_player_load
# average_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# Some columns should be summed.
# One column should be averaged.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
group_by(athlete_name, week) %>%
summarise(
  sessions = n(),
  total_duration = sum(duration_min),
  total_player_load = sum(player_load),
  average_player_load = mean(player_load),
  total_distance_m = sum(total_distance_m),
  total_hsr_m = sum(hsr_m)
) %>%
  print()


# ============================================================
# SECTION 16 — FILTER THEN SUMMARISE
# ============================================================
# TASK:
# For First Team only, create a weekly volume summary by athlete.
#
# Return:
# athlete_name
# week
# sessions
# total_player_load
# total_distance_m
# total_hsr_m
#
# MEDIUM HINT:
# First narrow the data.
# Then group and summarize what remains.
# ============================================================

# YOUR CODE HERE
#%% 
weekly_loads %>%
filter(team == "First Team") %>%
group_by(athlete_name, week) %>%
summarise(
  sessions = n(),
  total_player_load = sum(player_load),
  total_distance_m = sum(total_distance_m),
  total_hsr_m = sum(hsr_m)
) %>%
  print()



# ============================================================
# SECTION 17 — FINAL DAY 6 TABLE
# ============================================================
# TASK:
# Build the final weekly volume summary table.
#
# Return:
# athlete_name
# team
# week
# sessions
# total_duration
# total_player_load
# average_player_load
# total_distance_m
# total_hsr_m
# weekly_load_category
#
# Rules for weekly_load_category:
# 2000 or higher = High
# 1500 to 1999 = Moderate
# Below 1500 = Low
#
# MEDIUM HINT:
# This combines the day:
# grouping, summaries, averages, and a new category.
#
# Be careful:
# the category should be based on the weekly total,
# not one single session.
# ============================================================

# YOUR CODE HERE
# %%
weekly_loads %>%
group_by(athlete_name, team, week) %>%
summarise(
  sessions = n(),
  total_duration = sum(duration_min),
  total_player_load = sum(player_load),
  average_player_load = mean(player_load),
  total_distance_m = sum(total_distance_m),
  total_hsr_m = sum(hsr_m),
  weekly_load_category = case_when(
    total_player_load >= 2000 ~ "High",
    total_player_load >= 1500 & total_player_load < 2000 ~ "Moderate",
    total_player_load < 1500 ~ "Low"
  )
) %>%
  print()
# ============================================================
# SECTION 18 — SORT THE FINAL TABLE
# ============================================================
# TASK:
# Repeat Section 17, then sort by:
# team
# athlete_name
#
# MEDIUM HINT:
# Build the summary first.
# Then arrange the rows in a cleaner order.
# ============================================================

# YOUR CODE HERE
#%%
weekly_loads %>%
group_by(athlete_name, team, week) %>%
summarise(
  sessions = n(),
  total_duration = sum(duration_min),
  total_player_load = sum(player_load),
  average_player_load = mean(player_load),
  total_distance_m = sum(total_distance_m),
  total_hsr_m = sum(hsr_m),
  weekly_load_category = case_when(
    total_player_load >= 2000 ~ "High",
    total_player_load >= 1500 & total_player_load < 2000 ~ "Moderate",
    total_player_load < 1500 ~ "Low"
  )
) %>%
arrange(team, athlete_name) %>%
  print()

# ============================================================
# SECTION 19 — WRITE YOUR 5 BASE R PIPELINES
# ============================================================
# Write 5 clean pipelines on your own.
#
# They should cover:
# 1) select
# 2) filter
# 3) mutate
# 4) summarise
# 5) group_by plus summarise
#
# MEDIUM HINT:
# These can be similar to earlier sections,
# but write them intentionally instead of copying.
# ============================================================


# PIPELINE 1
# YOUR CODE HERE
#%%
weekly_loads %>%
  select(athlete_name, team, week, player_load, duration_min, total_distance_m, hsr_m) %>%
  print()


# PIPELINE 2
# YOUR CODE HERE
#%%
weekly_loads %>%
  filter(team == "First Team") %>%
  print()


# PIPELINE 3
# YOUR CODE HERE
#%%
weekly_loads %>%
  mutate(load_per_min = round(player_load / duration_min, 2)) %>%
  print()

# PIPELINE 4
# YOUR CODE HERE
#%%
weekly_loads %>%
  summarise(
    total_sessions = n(),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load)
  ) %>%
  print()


# PIPELINE 5
# YOUR CODE HERE
#%%
weekly_loads %>%
  group_by(athlete_name) %>%
  summarise(
    total_sessions = n(),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load)
  ) %>%
  print()

# ============================================================
# SECTION 20 — THINKING QUESTIONS
# ============================================================
# Answer these in comments:
#
# 1) What does filter() do?
# 2) What does mutate() do?
# 3) What does summarise() do?
# 4) Why do we use group_by() before summarise()?
# 5) In sport science, why would a weekly volume summary be useful?
# ============================================================

# YOUR CODE HERE
#1 filter() is used to keep only the rows that match a certain condition. It allows you to narrow down your data based on specific criteria, such as filtering for a particular team or session type.
#2  mutate() is used to create new columns or modify existing ones based on calculations or transformations. It allows you to add new information to your data frame, such as calculating load per minute or categorizing player load into different levels.
#3 summarise() is used to reduce multiple rows of data into a single summary value. It allows you to calculate aggregate statistics, such as total player load or average player load, for a group of data.
#4 We use group_by() before summarise() to ensure that the summary statistics are calculated for each group separately, rather than for the entire dataset as a whole.
#5 In sport science, a weekly volume summary would be useful for monitoring an athlete's training load, identifying trends over time, and making informed decisions about training adjustments to optimize performance and reduce injury risk.

# ============================================================
# END OF DAY 6 CHECKLIST
# ============================================================
# You are done when:
# [ ] You can select columns
# [ ] You can filter rows
# [ ] You can create calculated columns with mutate
# [ ] You can summarize the whole data frame
# [ ] You can group by athlete
# [ ] You can group by athlete and week
# [ ] You can build the final weekly volume summary table
# [ ] You wrote 5 base R pipelines on your own
# ============================================================
#CODE ALL IN ONE
library(dplyr)

weekly_loads <- data.frame(
  athlete_name = c(
    "Edson Mhlanga", "Edson Mhlanga", "Edson Mhlanga", "Edson Mhlanga",
    "Chris Young", "Chris Young", "Chris Young", "Chris Young",
    "Marcus Reed", "Marcus Reed", "Marcus Reed", "Marcus Reed",
    "Jalen Price", "Jalen Price", "Jalen Price", "Jalen Price"
  ),
  team = c(
    "First Team", "First Team", "First Team", "First Team",
    "First Team", "First Team", "First Team", "First Team",
    "First Team", "First Team", "First Team", "First Team",
    "Academy", "Academy", "Academy", "Academy"
  ),
  week = c(
    2, 2, 2, 2,
    2, 2, 2, 2,
    2, 2, 2, 2,
    2, 2, 2, 2
  ),
  date = c(
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23",
    "2026-04-20", "2026-04-21", "2026-04-22", "2026-04-23"
  ),
  day_type = c(
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD",
    "MD-3", "MD-2", "MD-1", "MD"
  ),
  session_type = c(
    "Training", "Training", "Training", "Match",
    "Training", "Training", "Training", "Match",
    "Training", "Training", "Lift", "Match",
    "Training", "Training", "Training", "Match"
  ),
  duration_min = c(
    75, 65, 45, 90,
    80, 70, 40, 90,
    70, 60, 45, 72,
    65, 55, 35, 85
  ),
  player_load = c(
    520, 460, 280, 780,
    610, 500, 250, 830,
    490, 430, 210, 690,
    430, 360, 190, 690
  ),
  total_distance_m = c(
    6200, 5400, 3400, 9800,
    6900, 5900, 3100, 10100,
    5800, 5100, 1200, 8200,
    5200, 4400, 2600, 9100
  ),
  hsr_m = c(
    420, 310, 140, 760,
    500, 360, 110, 820,
    390, 290, 0, 610,
    280, 220, 80, 700
  )
)

print(weekly_loads)

str(weekly_loads)

weekly_loads %>%
  select(athlete_name, week, day_type, session_type, player_load) %>%
  print()

weekly_loads %>%
  filter(team == "First Team") %>%
  select(athlete_name, week, day_type, session_type, player_load) %>%
  print()

weekly_loads %>%
  filter(session_type == "Training") %>%
  select(athlete_name, week, day_type, session_type, player_load) %>%
  print()

weekly_loads %>%
  filter(player_load >= 500) %>%
  select(athlete_name, week, day_type, session_type, player_load) %>%
  print()

weekly_loads %>%
  mutate(load_per_min = player_load / duration_min) %>%
  print()

weekly_loads %>%
  mutate(load_per_min = round(player_load / duration_min, 2)) %>%
  select(athlete_name, week, day_type, session_type, player_load, load_per_min) %>%
  print()

weekly_loads %>%
  mutate(
    load_category = case_when(
      player_load >= 700 ~ "High",
      player_load >= 400 ~ "Moderate",
      player_load < 400 ~ "Low"
    )
  ) %>%
  print()

weekly_loads %>%
  summarise(
    total_player_load = sum(player_load)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name, week) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name, week) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load),
    total_distance_m = sum(total_distance_m),
    total_hsr_m = sum(hsr_m)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name, week) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load),
    total_distance_m = sum(total_distance_m),
    total_hsr_m = sum(hsr_m)
  ) %>%
  print()

weekly_loads %>%
  filter(team == "First Team") %>%
  group_by(athlete_name, week) %>%
  summarise(
    sessions = n(),
    total_player_load = sum(player_load),
    total_distance_m = sum(total_distance_m),
    total_hsr_m = sum(hsr_m)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name, team, week) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load),
    total_distance_m = sum(total_distance_m),
    total_hsr_m = sum(hsr_m),
    weekly_load_category = case_when(
      total_player_load >= 2000 ~ "High",
      total_player_load >= 1500 ~ "Moderate",
      total_player_load < 1500 ~ "Low"
    )
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name, team, week) %>%
  summarise(
    sessions = n(),
    total_duration = sum(duration_min),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load),
    total_distance_m = sum(total_distance_m),
    total_hsr_m = sum(hsr_m),
    weekly_load_category = case_when(
      total_player_load >= 2000 ~ "High",
      total_player_load >= 1500 ~ "Moderate",
      total_player_load < 1500 ~ "Low"
    )
  ) %>%
  arrange(team, athlete_name) %>%
  print()

weekly_loads %>%
  select(athlete_name, team, week, player_load, duration_min, total_distance_m, hsr_m) %>%
  print()

weekly_loads %>%
  filter(team == "First Team") %>%
  print()

weekly_loads %>%
  mutate(load_per_min = round(player_load / duration_min, 2)) %>%
  print()

weekly_loads %>%
  summarise(
    total_sessions = n(),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load)
  ) %>%
  print()

weekly_loads %>%
  group_by(athlete_name) %>%
  summarise(
    total_sessions = n(),
    total_player_load = sum(player_load),
    average_player_load = mean(player_load)
  ) %>%
  print()