# ================================
# 📅 DAY 7 — R + Power BI TRAINING
# ================================

# -------------------------------
# 1. Load Data Into R
# -------------------------------
# Hint: Create a small dataframe representing athlete wellness or workloads.
# Keep it simple: 5 athletes, 2–3 variables.

athletes <- data.frame(
  name = c("Andy","Noah","Zach","Ty","Leo"),
  sleep = c(7.5, 6.8, 8.2, 7.9, 6.5),
  rpe = c(6, 7, 8, 5, 7),
  minutes = c(75, 60, 95, 50, 80)
)

# View the data
athletes  # Hint: check if it prints correctly

# %%
# -------------------------------
# 2. Summary Statistics
# -------------------------------
# Hint: try summary(), mean(), sd()

summary(athletes)

# Hint: Calculate mean sleep and sd sleep
# mean(____)
# sd(____)

summary(athletes)
mean(athletes$sleep)
sd(athletes$sleep)
mean(athletes$rpe) 
sd(athletes$rpe)
mean(athletes$minutes)
sd(athletes$minutes)

# %%
# -------------------------------
# 3. Create a Training Load Column
# -------------------------------
# Hint: load = rpe * minutes

athletes$load <- athletes$rpe * athletes$minutes

# Check the updated dataframe
athletes

# %%
# -------------------------------
# 4. Basic Checks (Sport Science Style)
# -------------------------------
# Hint: Look for outliers or red flags.
# Try range(), max(), min()

# Example:
# max(athletes$load)
# range(athletes$sleep)

max(athletes$load)
min(athletes$sleep)
range(athletes$rpe)

# %%
# -------------------------------
# 5. Export Data for Power BI
# -------------------------------
# Hint: Write to CSV so you can upload to Power BI Online.

write.csv(athletes, "day7_athletes.csv", row.names = FALSE)

# %%
# -------------------------------
# NEXT STEPS (Power BI — no code)
# -------------------------------
# 1. Upload day7_athletes.csv to Power BI Online
# 2. Create:
#    - A bar chart for load per athlete
#    - A column chart for sleep vs RPE
#    - A card visual showing avg load
# 3. Add a slicer for athlete name
# 4. Add one "insight" text box (your interpretation)
