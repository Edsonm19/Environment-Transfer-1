# ============================================================
# DAY 4 — PYTHON FUNCTIONS & SPORT SCIENCE APPLICATIONS
# Run each cell individually in VS Code using the "Run Cell" button
# ============================================================

# %%

# ------------------------------------------------------------
# CELL 1 — Review: Lists and Dictionaries
# ------------------------------------------------------------
# Run this cell first. It creates example player data we'll use today.
# ------------------------------------------------------------

players = [
    {"name": "Ava", "load": 2200, "rpe": 5.5},
    {"name": "Noah", "load": 1850, "rpe": 6.2},
    {"name": "Zach", "load": 2600, "rpe": 7.1},
    {"name": "Liam", "load": 1950, "rpe": 5.8}
]

print("Player data loaded:")
for p in players:
    print(p)


# %%

# ------------------------------------------------------------
# CELL 2 — Writing Your First Function
# ------------------------------------------------------------
# Task: Write a function that calculates the average load of all players.
#
# Example:
#   def average_load(data):
#       ...
# ------------------------------------------------------------
# ✅ INSERT YOUR CODE BELOW THIS LINE
# ------------------------------------------------------------
    def average_load(data):
        total_load = 0
        for player in data:
            total_load += player["load"]
        avg = total_load / len(data)
        return avg



# %%

# ------------------------------------------------------------
# CELL 3 — Testing Your Function
# ------------------------------------------------------------
# After writing average_load(), run this cell to test it.
# Expected output: Average should be around 2150–2200.
# ------------------------------------------------------------

avg = average_load(players)
print("Average Team Load:", avg)

# %%

# ------------------------------------------------------------
# CELL 4 — Function with Conditional Logic
# ------------------------------------------------------------
# Task: Write a function that classifies a player's load category.
# Rules:
#   >2500 → "Overload"
#   2000–2500 → "High"
#   1500–1999 → "Moderate"
#   <1500 → "Light"
#
# ✅ INSERT YOUR CODE BELOW THIS LINE
# ------------------------------------------------------------

def classify_load(load):
    if load > 3500:
        return "Overload"
    elif 2000 <= load <= 2500:
        return "High"
    elif 1500 <= load <= 1999:
        return "Moderate"
    else:
        return "Light"


# %%

# ------------------------------------------------------------
# CELL 5 — Apply the Classification Function
# ------------------------------------------------------------
# Loop through players, print each player's name and their load category.
# Expected Output Example:
#   Ava → High
#   Noah → Moderate
# ------------------------------------------------------------

for p in players:
    category = classify_load(p["load"])
    print(p["name"], "→", category)


# %%

# ------------------------------------------------------------
# CELL 6 — Combining Functions
# ------------------------------------------------------------
# Task: Create a function called team_summary() that:
#   1. Prints average load (use your previous function)
#   2. Prints the total team RPE
#   3. Prints how many players were in "Overload"
#
# ✅ INSERT YOUR CODE BELOW THIS LINE
# ------------------------------------------------------------

def team_summary(data):
    avg_load = average_load(data)
    total_rpe = sum(player["rpe"] for player in data)
    overload_count = sum(1 for player in data if classify_load(player["load"]) == "Overload")
    
    print("Team Summary:")
    print("Average Load:", avg_load)
    print("Total Team RPE:", total_rpe)
    print("Number of Players in Overload:", overload_count)


# %%

# ------------------------------------------------------------
# CELL 7 — Run the Team Summary
# ------------------------------------------------------------
# Once team_summary() is written, run this cell.
# ------------------------------------------------------------

team_summary(players)


# %%

# ------------------------------------------------------------
# CELL 8 — Challenge (Optional)
# ------------------------------------------------------------
# 1. Add a new player with a random load and RPE.
# 2. Re-run the team_summary() and see how the averages change.
# ✅ INSERT YOUR CODE BELOW THIS LINE
# ------------------------------------------------------------

players.append({"name": "Julian", "load": 4200, "rpe": 8.0})
team_summary(players)
print(players)


# %%

# ------------------------------------------------------------
# CELL 9 — Reflection
# ------------------------------------------------------------
# Optional questions for your notes:
# 1. How does defining functions make your code cleaner?
# 2. How could you use these same functions to analyze jump height,
#    sprint speed, or recovery data?
# ------------------------------------------------------------

