# DAY 15
# Python scripting, loops, functions, and sport data handling
# Focus: GPS, HR, RPE datasets
# Outcome: build a small, clean pipeline that (1) loads data, (2) validates it, (3) computes a few sport metrics,
# (4) uses loops + functions cleanly, and (5) exports a Looker-ready CSV.
# %%
import pandas as pd
# %%
# 👉 YOUR CODE HERE
# 1) Create or load your dataset
#    Option A (recommended for now): create a realistic sample dataset in-code (list of dicts)
#    Option B: load a CSV (e.g., "gps_hr_rpe.csv") if you already have one
#
# Required columns (exact names):
# athlete_id, date, gps_total_distance_m, gps_hsr_distance_m, avg_hr_bpm, session_rpe, duration_min
#
# If you choose Option A, include at least 8–20 rows across 2–4 athletes and multiple dates.
df = [
    {"athlete_id": "A01", "date": "2025-01-02", "gps_total_distance_m": 5200, "gps_hsr_distance_m": 620,
     "avg_hr_bpm": 148, "session_rpe": 6, "duration_min": 75},
    {"athlete_id": "A01", "date": "2025-01-05", "gps_total_distance_m": 6100, "gps_hsr_distance_m": 740,
     "avg_hr_bpm": 152, "session_rpe": 7, "duration_min": 80},
    {"athlete_id": "A01", "date": "2025-01-08", "gps_total_distance_m": 4500, "gps_hsr_distance_m": 410,
     "avg_hr_bpm": 141, "session_rpe": 5, "duration_min": 65},
    {"athlete_id": "A01", "date": "2025-01-10", "gps_total_distance_m": 7000, "gps_hsr_distance_m": 980,
     "avg_hr_bpm": 159, "session_rpe": 8, "duration_min": 90},

    {"athlete_id": "A02", "date": "2025-01-03", "gps_total_distance_m": 4800, "gps_hsr_distance_m": 530,
     "avg_hr_bpm": 145, "session_rpe": 6, "duration_min": 70},
    {"athlete_id": "A02", "date": "2025-01-06", "gps_total_distance_m": 5500, "gps_hsr_distance_m": 610,
     "avg_hr_bpm": 150, "session_rpe": 7, "duration_min": 78},
    {"athlete_id": "A02", "date": "2025-01-09", "gps_total_distance_m": 4200, "gps_hsr_distance_m": 360,
     "avg_hr_bpm": 139, "session_rpe": 5, "duration_min": 60},
    {"athlete_id": "A02", "date": "2025-01-11", "gps_total_distance_m": 6400, "gps_hsr_distance_m": 860,
     "avg_hr_bpm": 158, "session_rpe": 8, "duration_min": 88},

    {"athlete_id": "A03", "date": "2025-01-02", "gps_total_distance_m": 3900, "gps_hsr_distance_m": 290,
     "avg_hr_bpm": 136, "session_rpe": 4, "duration_min": 55},
    {"athlete_id": "A03", "date": "2025-01-05", "gps_total_distance_m": 5100, "gps_hsr_distance_m": 520,
     "avg_hr_bpm": 149, "session_rpe": 6, "duration_min": 72},
    {"athlete_id": "A03", "date": "2025-01-08", "gps_total_distance_m": 4700, "gps_hsr_distance_m": 450,
     "avg_hr_bpm": 144, "session_rpe": 5, "duration_min": 68},
    {"athlete_id": "A03", "date": "2025-01-10", "gps_total_distance_m": 5900, "gps_hsr_distance_m": 780,
     "avg_hr_bpm": 155, "session_rpe": 7, "duration_min": 82},
]

df = pd.DataFrame(df)


# %% 3) Basic cleaning / typing + quick checks (provided)
df["date"] = pd.to_datetime(df["date"])

numeric_cols = ["gps_total_distance_m", "gps_hsr_distance_m", "avg_hr_bpm", "session_rpe", "duration_min"]
df[numeric_cols] = df[numeric_cols].apply(pd.to_numeric, errors="coerce")

print("Shape:", df.shape)
print("\nMissing values:\n", df.isna().sum())
df.head()

# %% 4) Define sport-metric functions (YOU fill)
def calc_srpe_load(session_rpe: float, duration_min: float) -> float:
    # 👉 YOUR CODE HERE
    return session_rpe * duration_min

def calc_hsr_pct(gps_hsr_distance_m: float, gps_total_distance_m: float) -> float:
    # 👉 YOUR CODE HERE
    return (gps_hsr_distance_m / gps_total_distance_m) * 100 if gps_total_distance_m > 0 else 0.0

def calc_hr_intensity(avg_hr_bpm: float) -> str:
    # 👉 YOUR CODE HERE
    return "Low" if avg_hr_bpm < 140 else "Moderate" if 140 <= avg_hr_bpm < 160 else "High"



# %% 5) Use a loop to create new columns (YOU fill)
srpe_load_list = [] 
hsr_pct_list = []
hr_intensity_list = []

# 👉 YOUR CODE HERE
# Loop through rows (iterrows is fine for this lesson)
# Append to each list using your functions
# for _, row in df.iterrows():
#     ...
for _, row in df.iterrows():

    srpe_load = calc_srpe_load(row["session_rpe"], row["duration_min"])
    srpe_load_list.append(srpe_load)
    hsr_pct = calc_hsr_pct(row["gps_hsr_distance_m"], row["gps_total_distance_m"])
    hsr_pct_list.append(hsr_pct)
    hr_intensity = calc_hr_intensity(row["avg_hr_bpm"])
    hr_intensity_list.append(hr_intensity)


# 👉 YOUR CODE HERE
# Assign lists back to df as new columns:
df["srpe_load"] = srpe_load_list
df["hsr_pct"] = hsr_pct_list
df["hr_intensity"] = hr_intensity_list

df.head()

# %% 6) Reusable athlete-level summary function
def build_athlete_summary(df_in: pd.DataFrame) -> pd.DataFrame:
    summary = (
        df_in.groupby("athlete_id", as_index=False)
        .agg(
            sessions=("date", "count"),
            avg_total_dist_m=("gps_total_distance_m", "mean"),
            avg_hsr_pct=("hsr_pct", "mean"),
            avg_hr=("avg_hr_bpm", "mean"),
            avg_srpe_load=("srpe_load", "mean"),
        )
    )
    return summary

summary = build_athlete_summary(df)
type(summary), summary


# %% 7) One simple flag/check (YOU fill)
# Goal: flag sessions above athlete average sRPE load (boolean column)
# 👉 YOUR CODE HERE
# athlete_avg = ...
# df["flag_high_srpe_load"] = ...
athlete_avg = summary.set_index("athlete_id")["avg_srpe_load"].to_dict()

df["flag_high_srpe_load"] = df.apply(
    lambda row: row["srpe_load"] > athlete_avg[row["athlete_id"]],
    axis=1
)

df[["athlete_id", "date", "srpe_load", "flag_high_srpe_load"]] \
  .sort_values(["athlete_id", "date"])
# %% 8) Export Looker-ready CSVs (YOU fill)
# summary.to_csv("day15_athlete_summary_looker_ready.csv", index=False)
summary.to_csv("day15_athlete_summary_looker_ready.csv", index=False)
# df.to_csv("day15_sessions_looker_ready.csv", index=False)
df.to_csv("day15_sessions_looker_ready.csv", index=False)
