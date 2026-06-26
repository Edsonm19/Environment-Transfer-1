# %%
import sqlite3
from pathlib import Path
import pandas as pd


# %%
# DAY 9: SQL + Python + pandas
#
# Goal:
# Write SQL queries inside Python,
# run them against a SQLite database,
# save the result as a pandas DataFrame,
# and inspect the DataFrame.
#
# Main idea:
# SQL gets the data.
# pandas lets you inspect and work with the result in Python.


# %%
# SETUP 1:
# Find your main Coding project folder.

project_folder = Path("/Users/edsonmhlanga/Desktop/Coding")

print(project_folder)


# %%
# SETUP 2:
# Build the path to your SQLite database.

db_path = project_folder / "data" / "athlete_data.db"

print(db_path)
print(db_path.exists())
# %%
# SETUP 3:
# Connect Python to the SQLite database.

conn = sqlite3.connect(db_path)


# %%
# SETUP 4:
# Check what tables exist inside the database.
#
# You do not need to memorize this query yet.
# This is just a database check.

tables = pd.read_sql_query(
    """
    SELECT name
    FROM sqlite_master
    WHERE type = 'table';
    """,
    conn
)

print(tables)


# %%
# SETUP 5:
# Check the columns inside the training_loads table.
#
# Use this to confirm the exact column names.
# Pay attention to whether it says:
# athlete_name
# or
# athletes_name

columns = pd.read_sql_query(
    """
    PRAGMA table_info(training_loads);
    """,
    conn
)

print(columns)


# %%
# TASK 1:
# Write a SQL query that pulls every column
# from the training_loads table.
#
# What you need:
# SELECT
# FROM
#
# Hint:
# In SQL, one symbol means "all columns."

query_1 = """

"""

df = pd.read_sql_query(query_1, conn)

print(df)


# %%
# TASK 2:
# Inspect the DataFrame from Task 1.
#
# Do these three things:
# 1. Show the first few rows
# 2. Show the number of rows and columns
# 3. Show the column names
#
# pandas tools you may need:
# head()
# shape
# columns

# YOUR CODE HERE


# %%
# TASK 3:
# Write a SQL query that pulls only these columns:
#
# athlete_name or athletes_name
# session_type
# duration_min
# player_load
#
# from the training_loads table.
#
# Do not filter yet.
#
# What you need:
# SELECT
# FROM

query_2 = """

"""

selected_columns = pd.read_sql_query(query_2, conn)

print(selected_columns)


# %%
# TASK 4:
# Inspect the DataFrame from Task 3.
#
# Do these three things again:
# 1. Show the first few rows
# 2. Show the number of rows and columns
# 3. Show the column names

# YOUR CODE HERE


# %%
# TASK 5:
# Write a SQL query that pulls only these columns:
#
# athlete_name or athletes_name
# session_type
# duration_min
# player_load
#
# from the training_loads table.
#
# This time, filter to only rows where player_load is greater than 300.
#
# What you need:
# SELECT
# FROM
# WHERE

query_3 = """

"""

high_loads = pd.read_sql_query(query_3, conn)

print(high_loads)


# %%
# TASK 6:
# Inspect the DataFrame from Task 5.
#
# Do these three things:
# 1. Show the first few rows
# 2. Show the number of rows and columns
# 3. Show the column names

# YOUR CODE HERE


# %%
# TASK 7:
# Write a SQL query that pulls:
#
# athlete_name or athletes_name
# session_type
# player_load
#
# from the training_loads table.
#
# Filter to only rows where session_type is a training session.
#
# Important:
# First look at your table and see exactly how training sessions are written.
# It might be:
# Training
# training
# Practice
# practice
#
# What you need:
# SELECT
# FROM
# WHERE

query_4 = """

"""

training_only = pd.read_sql_query(query_4, conn)

print(training_only)


# %%
# TASK 8:
# Write a SQL query that pulls:
#
# athlete_name or athletes_name
# session_type
# duration_min
# player_load
#
# from the training_loads table.
#
# Sort the result so the highest player_load values appear first.
#
# What you need:
# SELECT
# FROM
# ORDER BY

query_5 = """

"""

sorted_loads = pd.read_sql_query(query_5, conn)

print(sorted_loads)


# %%
# TASK 9:
# Inspect the sorted result.
#
# Show only the first 5 rows.
#
# This should help you answer:
# Which sessions had the highest player_load?

# YOUR CODE HERE


# %%
# TASK 10:
# Reflection questions.
#
# Answer these in comments below:
#
# 1. What does pd.read_sql_query() do?
# 2. What does the SQL query control?
# 3. What does pandas help you inspect after the query runs?
# 4. What is the difference between query_1 and query_3?

# YOUR ANSWERS HERE


# %%
# END:
# Close the database connection.

conn.close()