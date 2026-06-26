# ===============================================================
# DAY 9 — R Visualization and Statistics for Workload & Recovery
# Weekly Training Volumes Dataset
# Your Answers Needed (Hints Included)
# ===============================================================

library(tidyverse)

# ---------------------------------------------------------------
# A. CREATE WEEKLY TRAINING VOLUME DATA (base dataset)
# ---------------------------------------------------------------
training <- tibble(
  week = 1:8,
  total_volume = c(420, 510, 480, 550, 600, 580, 620, 590),
  high_intensity = c(90, 110, 100, 130, 150, 140, 160, 145),
  low_intensity = c(330, 400, 380, 420, 450, 440, 460, 445)
)

print("=== Training Volume Dataset ===")
print(training)

# ---------------------------------------------------------------
# B. SUMMARY STATISTICS (YOU DO THE CALCULATIONS)
# ---------------------------------------------------------------

# 👉 1. Compute the average weekly total volume
# (Hint: mean() will be helpful)
# avg_volume <- 

avg_volume <- mean(training$total_volume)
print(paste("Average Weekly Total Volume:", avg_volume))

# 👉 2. Compute standard deviation of weekly volume
# (Hint: sd() looks familiar)
# sd_volume <- 
sd_volume <- sd(training$total_volume)
print(paste("Standard Deviation of Weekly Volume:", sd_volume))

# 👉 3. Create a new column: ratio of high-intensity to total volume
# (Hint: mutate() is your friend)
# training <- training %>%
#   mutate(______ = ______ / ______)

training <- training %>%
    mutate(high_intensity_ratio = high_intensity / total_volume)

# ---------------------------------------------------------------
# C. VISUALIZATION — WEEKLY VOLUME LINE PLOT
# ---------------------------------------------------------------

# 👉 Create a line plot of total_volume vs. week
# (Hint: ggplot + geom_line)
# ggplot(training, aes(x = week, y = total_volume)) +
#     _______() +
#     labs(title = "Weekly Training Volume",
#          x = "Week", y = "Total Volume")

ggplot(training, aes(x = week, y = total_volume)) +
  geom_line() +
  labs(title = "Weekly Training Volume",
       x = "Week", y = "Total Volume")


# ---------------------------------------------------------------
# D. VISUALIZATION — HIGH VS LOW INTENSITY BAR CHART
# ---------------------------------------------------------------

# 👉 Create a grouped bar chart comparing high_intensity and low_intensity
# (Hint: pivot_longer first)
# training_long <- training %>%
#   pivot_longer(cols = c(high_intensity, low_intensity),
#                names_to = "type",
#                values_to = "volume")

# ggplot(training_long, aes(x = week, y = volume, fill = type)) +
#     _______() +
#     labs(title = "High vs Low Intensity Volume",
#          x = "Week", y = "Volume")

training_long <- training %>%
  pivot_longer(cols = c(high_intensity, low_intensity),
               names_to = "type",
               values_to = "volume")

ggplot(training_long, aes(x = week, y = volume, fill = type)) +
  geom_bar(stat = "identity") +
  labs(title = "High vs Low Intensity Volume",
       x = "Week", y = "Volume")

# ---------------------------------------------------------------
# E. RECOVERY MODEL (MINI STATS TASK)
# ---------------------------------------------------------------

# 👉 Create a simple recovery_score column
# (Hint: think along the lines of: high load → lower recovery score)
# training <- training %>%
#   mutate(recovery_score = ______)

# 👉 Compute correlation between total_volume and recovery_score
# (Hint: cor() is a one-line function)
# cor_value <- 
# print(paste("Correlation:", cor_value))

training <- training %>%
  mutate(recovery_score = 100 - (high_intensity_ratio * 100))

cor_value <- cor(training$total_volume, training$recovery_score)
print(paste("Correlation between Total Volume and Recovery Score:", cor_value))

# ---------------------------------------------------------------
# END OF DAY 9 (R)
# ---------------------------------------------------------------
