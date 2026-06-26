# %% ---------------------------------------------
# DAY 8 — Python Sport Data Pipeline (Your Answers Required)
# GPS • HR • RPE Handling, Functions, Summaries
# ------------------------------------------------

import pandas as pd

# ----------------------------
# A. CREATE DATASETS
# ----------------------------
gps = pd.DataFrame({
    "name": ["Andy","Noah","Zach","Mark"],
    "total_distance": [7200, 6500, 8000, 7000],
    "hsr": [420, 390, 500, 410],
    "max_velocity": [31.2, 30.5, 32.8, 31.0]
})

hr = pd.DataFrame({
    "name": ["Andy","Noah","Zach","Mark"],
    "avg_hr": [158, 150, 162, 155],
    "max_hr": [187, 182, 194, 188]
})

rpe = pd.DataFrame({
    "name": ["Andy","Noah","Zach","Mark"],
    "session_rpe": [350, 290, 410, 330]
})

# %% ---------------------------------------------
# B. MERGE ALL DATASETS
# ------------------------------------------------
# SUBTLE HINT: Think about chaining two merges using the same key.
df = gps.merge(hr, on="name", how="left").merge(rpe, on="name", how="left")

# %% ---------------------------------------------
# C. NEW COLUMNS — YOU DO THESE
# ------------------------------------------------

# 1. Total load = distance × (RPE/100)
# (Hint: multiply the two columns directly)
# 👉 YOUR CODE HERE:
df["total_load"] = df["total_distance"] * (df["session_rpe"]/100)
#%%
df.head
#%%
# 2. Intensity index = max_hr / avg_hr
# (Hint: ratios often highlight cardiovascular strain)
# 👉 YOUR CODE HERE: 
df["intensity_index"] = df["max_hr"] / df["avg_hr"]

#%%
# 3. HSR density = hsr / total_distance
# (Hint: divide high-speed running by overall running volume)
# 👉 YOUR CODE HERE:
df["hsr_density"] = df["hsr"] / df["total_distance"]

#%%
# 4. Velocity score = max velocity ÷ team average
team_avg_vel = df["max_velocity"].mean()
# (Hint: comparing something to the team requires division)
# 👉 YOUR CODE HERE:

df["velocity_score"] = df["max_velocity"] / df["max_velocity"].mean()
# %% ---------------------------------------------
# D. FUNCTIONS — YOU WRITE BOTH
# ------------------------------------------------

# 👉 Write classify_fatigue(load)
# (Hint: think about comparing to certain load thresholds)

# YOUR CODE HERE: FILL IN THE FUNCTION
def classify_fatigue(load):
    if load > 27000:
        return "Possibly Fatigued"
    elif load > 20000:
        return "Expected"
    elif load > 15000:
        return "Fresh"
    else: 
        return "Undertrained"


#%%
# 👉 Write velocity_rating(score)
# (Hint: slightly above 1.0 usually means above team average)
 # YOUR CODE HERE: FILL IN THE FUNCTION
def velocity_rating(score):
    if score >= 1.05:
        return "Above Average"
    elif score >= 0.95:
        return "Average"
    else:
        return "Below Average"



# %% ---------------------------------------------
# E. APPLY FUNCTIONS — YOU COMPLETE THESE LINES
# ------------------------------------------------

# 👉 Use df["col"].apply(function_name)
# (Hint: .apply() takes one argument)
# df["fatigue_status"] = 
# df["speed_status"] = 

df["fatigue_status"] = df["total_load"].apply(classify_fatigue)
df["speed_status"] = df["velocity_score"].apply(velocity_rating)



# %% ---------------------------------------------
# F. SUMMARY OUTPUTS — DO NOT ANSWER, JUST RUN
# ------------------------------------------------

print("\n===== DAY 8 SUMMARY =====\n")

# 👉 You will eventually replace the blanks above so this prints meaningfully.
print("Highest HSR Athlete:", df.loc[df["hsr"].idxmax(), "name"])
print("Lowest Total Load Athlete:", df.loc[df["total_distance"].idxmin(), "name"])

print("\nAverage Intensity Index:", round(df["intensity_index"].mean(), 3))

fatigued_count = (df["fatigue_status"] == "Fatigued").sum()
print("Number of Fatigued Athletes:", fatigued_count)

print("\n--- FULL DATAFRAME ---")
print(df)

# %% ---------------------------------------------
# END OF DAY 8
# ------------------------------------------------