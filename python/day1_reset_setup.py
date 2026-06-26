# day1_reset_setup.py

# ============================================================
# DAY 1 — RESET & SETUP
# Goal:
# 1) Make sure your Python environment works
# 2) Practice running a script from top to bottom
# 3) Review basic syntax
# 4) Build a tiny athlete load table
# 5) Create one new column
# 6) Look at the data
# 7) Make a basic chart
#
# Instructions:
# - Work from top to bottom
# - Do NOT skip ahead
# - Run sections as you complete them
# - Fill in every spot that says: 👉 YOUR CODE HERE
# - Use the hints before asking for the answer
# ============================================================


# %%
# ============================================================
# SECTION 0 — BEFORE YOU START
# ============================================================
# In the terminal, make sure you are inside your Coding folder.
# Then activate your virtual environment.
#
# Mac command:
# source .venv/bin/activate
#
# Then run this file with either:
# python day1_reset_setup.py
#
# or run section by section in VS Code using # %%
# ============================================================


# %%
# ============================================================
# SECTION 1 — IMPORT THE TOOLS YOU NEED
# ============================================================
# You will need:
# - pandas
# - numpy
# - matplotlib.pyplot
#
# TASK:
# Import those three libraries using their common nicknames.
#
# HINT:
# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt
# ============================================================

# 👉 YOUR CODE HERE

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt



# %%
# ============================================================
# SECTION 2 — QUICK ENVIRONMENT CHECK
# ============================================================
# TASK:
# Print a message that lets you know the script is running.
#
# Example idea:
# "Python environment is working"
#
# Then run this section.
# If it prints, your script is working so far.
# ============================================================

# 👉 YOUR CODE HERE

print('Python environment is working')


# %%
# ============================================================
# SECTION 3 — BUILD A SMALL DATASET
# ============================================================
# We want a tiny athlete load dataset.
#
# Include 3 columns:
# - athlete
# - player_load
# - session_duration_min
#
# Use about 5 athletes.
#
# TASK:
# Create a Python dictionary called data
#
# HINT:
# A dictionary looks like:
# data = {
#     "column_name": [values],
#     "another_column": [values]
# }
# ============================================================

# 👉 YOUR CODE HERE
data = {
    'athlete': ['Evan', 'Cayden', 'Edson', 'Zane', 'Zach'],
    'player_load': [100, 150, 200, 250, 300],
    'session_duration_min': [30, 45, 60, 75, 90]
}



# %%
# ============================================================
# SECTION 4 — TURN THE DICTIONARY INTO A DATAFRAME
# ============================================================
# TASK:
# Convert your dictionary into a pandas DataFrame.
# Store it in a variable called df
#
# Then display or print df
#
# HINT:
# pd.DataFrame(...)
# ============================================================

# 👉 YOUR CODE HERE
df = pd.DataFrame(data)
print(df)


# %%
# ============================================================
# SECTION 5 — INSPECT THE DATA
# ============================================================
# TASK:
# Look at the basic structure of the dataframe.
#
# Use one command that helps you see:
# - column names
# - number of rows
# - data types
#
# HINT:
# There is a dataframe method called .info()
# ============================================================

# 👉 YOUR CODE HERE

df.info()


# %%
# ============================================================
# SECTION 6 — BASIC THINKING CHECK
# ============================================================
# Before coding more, answer these in comments:
#
# 1) How many rows are in your dataframe?
# 2) How many columns are in your dataframe?
# 3) Which column contains the athlete names?
#
# Write your answers below using comments.
# Example:
# # 1) ...
# ============================================================

# 👉 YOUR CODE HERE

#3
#5
# athlete


# %%
# ============================================================
# SECTION 7 — CREATE A NEW COLUMN
# ============================================================
# We want a new metric:
# player load per minute
#
# Formula:
# load_per_min = player_load / session_duration_min
#
# TASK:
# Create a new column in df called load_per_min
#
# Then print/display df again
#
# HINT:
# df["new_column"] = ...
# ============================================================

# 👉 YOUR CODE HERE


df['load_per_min'] = df['player_load'] / df['session_duration_min']
print(df)

# %%
# ============================================================
# SECTION 8 — ROUND THE NEW COLUMN
# ============================================================
# Right now the numbers may have too many decimals.
#
# TASK:
# Round load_per_min to 2 decimal places
#
# HINT:
# You can use .round(2)
# ============================================================

# 👉 YOUR CODE HERE

df['load_per_min'] = df['load_per_min'].round(2)
print(df)


# %%
# ============================================================
# SECTION 9 — SUMMARY STATISTICS
# ============================================================
# TASK:
# Generate summary statistics for the numeric columns.
#
# This should help you see:
# - count
# - mean
# - std
# - min
# - max
#
# HINT:
# There is a dataframe method called .describe()
# ============================================================

# 👉 YOUR CODE HERE

df.describe().round(2)


# %%
# ============================================================
# SECTION 10 — FIND THE HIGHEST VALUE
# ============================================================
# TASK:
# Find the athlete with the highest load_per_min
#
# Store that row in a variable called highest
# Then print/display highest
#
# HINT 1:
# idxmax() gives the row index of the maximum value in a column
#
# HINT 2:
# You may need:
# df.loc[ ... ]
# ============================================================

# 👉 YOUR CODE HERE

highest = df.loc[df['load_per_min'].idxmax()]
print(highest)


# %%
# ============================================================
# SECTION 11 — THINKING QUESTION
# ============================================================
# Answer in comments:
#
# Why might load_per_min be more useful than just player_load?
#
# Think in sport science terms:
# - session length
# - intensity
# - comparing athletes fairly
# ============================================================

# 👉 YOUR CODE HERE

#describes the intensity of the session



# %%
# ============================================================
# SECTION 12 — MAKE A BASIC BAR CHART
# ============================================================
# TASK:
# Make a bar chart of athlete on the x-axis and player_load on the y-axis
#
# Include:
# - a figure size
# - a title
# - x label
# - y label
# - show the plot
#
# HINT:
# plt.figure(...)
# plt.bar(...)
# plt.title(...)
# plt.xlabel(...)
# plt.ylabel(...)
# plt.show()
# ============================================================

# 👉 YOUR CODE HERE

plt.figure(figsize=(8, 5))
plt.bar(df['athlete'], df['player_load'])
plt.title('Player Load by Athlete')
plt.xlabel('Athlete')
plt.ylabel('Player Load')
plt.show()



# %%
# ============================================================
# SECTION 13 — REFLECTION
# ============================================================
# Answer these in comments after you finish:
#
# 1) What part felt easiest?
# 2) What part felt confusing?
# 3) What is a DataFrame in your own words?
# 4) What does it mean to create a new column from two old columns?
# ============================================================

# 👉 YOUR CODE HERE

# 1 creating a data frame
# 2 creating the table 
# 3 a table of data that can be manipulated 
# 4 it means the new column is a calculated measure of two other columns



# %%
# ============================================================
# SECTION 14 — OPTIONAL CHALLENGE
# ============================================================
# Only do this after everything else works.
#
# TASK:
# Add another new column called load_category
#
# Rule:
# - If player_load is 400 or more -> "High"
# - Otherwise -> "Moderate"
#
# You can do this several ways.
# Try it on your own first.
#
# HINT:
# One beginner-friendly way is to assign the column with np.where(...)
# But try to think first before using the hint.
# ============================================================

# 👉 YOUR CODE HERE

df['load_category'] = np.where(df['player_load'] >= 400, 'High', 'Moderate')
print(df)


# %%
# ============================================================
# END OF DAY 1 CHECKLIST
# ============================================================
# You are done when:
# [ ] The script runs
# [ ] Imports work
# [ ] The dataframe appears
# [ ] You created load_per_min
# [ ] You rounded the values
# [ ] You found the highest athlete
# [ ] Your chart displays
#
# When done, send me:
# 1) your filled-in code
# or
# 2) the first error you hit
#
# I’ll help you fix it without jumping too far ahead.
# ============================================================

# %% 
# Code all in one
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

print("Python environment is working")

data = {
    "athlete": ["Evan", "Cayden", "Edson", "Zane", "Zach"],
    "player_load": [100, 150, 200, 250, 300],
    "session_duration_min": [30, 45, 60, 75, 90]
}

df = pd.DataFrame(data)
print(df)

df.info()

df["load_per_min"] = df["player_load"] / df["session_duration_min"]
print(df)

df["load_per_min"] = df["load_per_min"].round(2)
print(df)

df.describe().round(2)

highest = df.loc[df["load_per_min"].idxmax()]
print(highest)


plt.figure(figsize=(8, 5))
plt.bar(df["athlete"], df["player_load"])
plt.title("Player Load by Athlete")
plt.xlabel("Athlete")
plt.ylabel("Player Load")
plt.show()

df["load_category"] = np.where(df["player_load"] >= 400, "High", "Moderate")
print(df)
# %%
