# ==================================================
# DAY 12 — R Recovery Models (Comparison Only)
# ==================================================

library(tidyverse)

df <- tibble(
  name = c("Andy","Noah","Zach","Mark"),
  total_load = c(25200, 18850, 32800, 23100),
  intensity_index = c(1.18, 1.21, 1.20, 1.21)
)

# Model A
SCALING_FACTOR <- 300
df <- df %>%
  mutate(recovery_A = 100 - (total_load / SCALING_FACTOR))

# Model B
INTENSITY_WEIGHT <- 0.004
df <- df %>%
  mutate(recovery_B = 100 - (total_load * intensity_index * INTENSITY_WEIGHT))

# Rankings
model_a_rank <- df %>% arrange(recovery_A)
model_b_rank <- df %>% arrange(recovery_B)

print(model_a_rank %>% select(name, recovery_A))
print(model_b_rank %>% select(name, recovery_B))
