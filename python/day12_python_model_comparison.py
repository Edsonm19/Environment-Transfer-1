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




# %% ---------------------------------------------
# DAY 12 — Python vs R: Recovery Model Comparison
# Compare two recovery models using the SAME data
# ------------------------------------------------

print("\n===== DAY 12: RECOVERY MODELS (PYTHON) =====\n")


# %% ---------------------------------------------
# DAY 12 — DATA SANITY CHECK
# ------------------------------------------------
# We reuse df from Day 8

required_cols = ["name", "total_load", "intensity_index"]

print("Available columns:")
print(df.columns)

print("\nPreview data used for recovery models:")
print(df[required_cols])


# %% ---------------------------------------------
# MODEL A — LINEAR LOAD-BASED RECOVERY
# ------------------------------------------------
# Concept:
# Higher load → proportionally lower recovery
# Formula:
# recovery_A = 100 - (total_load / scaling_factor)

SCALING_FACTOR = 300  # intentionally imperfect on purpose

# 👉 YOUR CODE HERE
df["recovery_A"] = 100 - (df["total_load"] / SCALING_FACTOR)

# %% ---------------------------------------------
# MODEL A — VALIDATION
# ------------------------------------------------

print("\nModel A output:")
print(df[["name", "total_load", "recovery_A"]])


# %% ---------------------------------------------
# MODEL B — INTENSITY-WEIGHTED RECOVERY
# ------------------------------------------------
# Concept:
# Load hurts recovery more when intensity is high
# Formula:
# recovery_B = 100 - (total_load × intensity_index × weight)

INTENSITY_WEIGHT = 0.004

# 👉 YOUR CODE HERE
# df["recovery_B"] =
df["recovery_B"] = 100 - (df["total_load"] * df["intensity_index"] * INTENSITY_WEIGHT)

# %% ---------------------------------------------
# MODEL B — VALIDATION
# ------------------------------------------------

print("\nModel B output:")
print(df[["name", "total_load", "intensity_index", "recovery_B"]])

# %% ---------------------------------------------
# MODEL COMPARISON — RANKINGS
# ------------------------------------------------
# Lowest recovery = worst recovered

# 👉 YOUR CODE HERE

model_a_rank = df.sort_values(by="recovery_A", ascending=True)
model_b_rank = df.sort_values(by="recovery_B", ascending=True)
# print(model_a_rank[["name", "recovery_A"]])
print(model_a_rank[["name", "recovery_A"]])
# print(model_b_rank[["name", "recovery_B"]])
print(model_b_rank[["name", "recovery_B"]])

# %%
print("\n--- Full DataFrame with Recovery Models ---")
print(df)

# %% ---------------------------------------------
# INTERPRETATION — WRITE IN COMMENTS
# ------------------------------------------------
# 1. Do Model A and Model B rank athletes differently?
# recovery models where the same
# 2. Which athletes are penalized more by intensity?
# Zach is penalized more by intensity due to his high intensity index.
# 3. Which model feels more realistic for sport?
# Model B feels more realistic as it accounts for both load and intensity, providing a more comprehensive view of recovery.
# 4. Which model would you trust for RTP decisions?
# Model B. When looking at recovery we want to consider as many objective measurable factors as possible.
# No single correct answer — reasoning matters.
