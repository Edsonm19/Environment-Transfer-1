# DAY 14
# Goal: Use R to validate and summarize data before visualization
# R is responsible for statistical checking
# Power BI is responsible for reporting and communication

library(tidyverse)

df <- read_csv("cleaned_data.csv")

# Initial structural checks
dim(df)
glimpse(df)
colSums(is.na(df))

# Basic descriptive statistics (dataset-level)
df %>%
  summarise(
    mean_load = mean(training_load, na.rm = TRUE),
    sd_load   = sd(training_load, na.rm = TRUE),
    min_load  = min(training_load, na.rm = TRUE),
    max_load  = max(training_load, na.rm = TRUE)
  )

# Aggregate (athlete-level)
df_summary <- df %>%
  group_by(athlete_id) %>%
  summarise(
    sessions = n(),
    avg_load = mean(training_load, na.rm = TRUE),
    avg_hr   = mean(average_hr, na.rm = TRUE),
    .groups  = "drop"
  )

df_summary

# Simple statistical check (variability per athlete)
df_variability <- df %>%
  group_by(athlete_id) %>%
  summarise(
    sessions   = n(),
    mean_load  = mean(training_load, na.rm = TRUE),
    sd_load    = sd(training_load, na.rm = TRUE),
    min_load   = min(training_load, na.rm = TRUE),
    max_load   = max(training_load, na.rm = TRUE),
    .groups    = "drop"
  )

df_variability

# Final Power BI-ready table (clean names, one row per athlete)
final_table <- df_summary %>%
  rename(
    AthleteID = athlete_id,
    Total_Sessions = sessions,
    Average_Training_Load = avg_load,
    Average_Heart_Rate = avg_hr
  )

final_table

# Export for Power BI
write_csv(final_table, "day14_powerbi_ready.csv")

# End of Day 14 R script