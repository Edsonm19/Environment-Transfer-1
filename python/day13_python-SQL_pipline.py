#DAY 13
#  Goal: Pull structured data with SQL and analyze it in Python
# SQL should handle filtering and structure
# Python should handle analysis and visualization

# 👉 YOUR CODE HERE
# Write a SQL query that:
# • selects an athlete identifier
# • selects a session date
# • selects 2–3 workload-related metrics
# • filters by a recent date range
# • orders results for time-based analysis

#%%
import pandas as pd
import sqlite3

# Create sample session data
data = {
    "athlete_id": ["A01", "A01", "A02", "A02"],
    "session_date": ["2025-01-02", "2025-01-05", "2025-01-03", "2025-01-06"],
    "total_distance": [5200, 6100, 4800, 5500],
    "average_heart_rate": [148, 152, 145, 150],
    "training_load": [320, 350, 300, 330]
}

df_seed = pd.DataFrame(data)

conn = sqlite3.connect("athlete_data.db")

df_seed.to_sql("sessions", conn, if_exists="replace", index=False)


#%%

sql_query = """
SELECT
    athlete_id,
    session_date,
    total_distance,
    average_heart_rate,
    training_load
FROM sessions
WHERE session_date >= '2025-01-01'
ORDER BY athlete_id, session_date;
"""

df = pd.read_sql(sql_query, conn)
df

# %%
df["session_date"] = pd.to_datetime(df["session_date"])

df.info()

summary = (
    df.groupby("athlete_id")
      .agg(
          sessions=("session_date", "count"),
          avg_load=("training_load", "mean"),
          avg_hr=("average_heart_rate", "mean")
      )
      .reset_index()
)

summary
# %%
import matplotlib.pyplot as plt

plt.figure()
plt.scatter(summary["avg_load"], summary["avg_hr"])
plt.xlabel("Average Training Load")
plt.ylabel("Average Heart Rate")
plt.title("Load vs Cardiovascular Response")
plt.show()
