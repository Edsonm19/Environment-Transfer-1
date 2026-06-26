# ============================================================
# DAY 1 — PYTHON FOUNDATIONS FOR SPORT SCIENCE
# Run each cell using VS Code "Run Cell" above each # %%
# ============================================================


# %%
# ------------------------------------------------------------
# CELL 1 — Warm-up: Basic List + Average Calculation
# ------------------------------------------------------------
# This cell gives you a quick intro to Python lists + math.
# Just run the cell. No changes needed yet.
# ------------------------------------------------------------

weekly_load = [450, 500, 520, 610, 590, 560]

average_load = sum(weekly_load) / len(weekly_load)
print("Average weekly load:", average_load)



# %%
# ------------------------------------------------------------
# CELL 2 — Python Data Structures Overview
# ------------------------------------------------------------
# These are the 3 structures you’ll use constantly in sport science.
# Simply run this cell and observe the printed outputs.
# ------------------------------------------------------------

# List (common for velocities, loads, HR, etc.)
velocities = [17.2, 18.1, 19.6, 20.3]
print("Velocities:", velocities)

# Dictionary (player-level information)
player = {
    "name": "Player A",
    "max_speed": 20.3,
    "high_speed_efforts": 14
}
print("Player dictionary:", player)

# List of dictionaries (team data)
team = [
    {"name": "Player A", "load": 550},
    {"name": "Player B", "load": 610},
    {"name": "Player C", "load": 480}
]
print("Team data:", team)



# %%
# ------------------------------------------------------------
# CELL 3 — Your Turn: Practice Editing Code
# ------------------------------------------------------------
# ✅ INSERT YOUR CODE BELOW THIS LINE
# Task:
#   1. Create your own list of 5 jump heights in centimeters.
#   2. Print the average jump height.
#
# Example structure:
#   jumps = [____, ____, ____, ____, ____]
#   avg_jump = ...
#   print(...)
# ------------------------------------------------------------





# %%
# ------------------------------------------------------------
# CELL 4 — Mini Project: Highest Load Player
# ------------------------------------------------------------
# This is your applied sport science task for the day.
# Run this cell after completing Cell 3.
# ------------------------------------------------------------

team = [
    {"name": "Player A", "load": 550},
    {"name": "Player B", "load": 610},
    {"name": "Player C", "load": 480}
]

highest = max(team, key=lambda x: x["load"])

print("Player with highest load:")
print(highest["name"], "→", highest["load"])



# %%
# ------------------------------------------------------------
# CELL 5 — Reflection (Optional)
# ------------------------------------------------------------
# You can answer these in comments or in a separate notes file.
#
# 1. Which data structure (list, dict, list-of-dicts) felt easiest?
# 2. How would you store:
#       - jump heights
#       - RPE values
#       - daily training loads
# 3. Are you comfortable running individual cells in VS Code?
# ------------------------------------------------------------
