import pandas as pd

data = {
    "athlete_id": ["A01", "A01", "A02", "A02"],
    "date": ["2025-01-02", "2025-01-05", "2025-01-03", "2025-01-06"],
    "training_load": [320, 350, 300, 330],
    "average_hr": [148, 152, 145, 150]
}

df = pd.DataFrame(data)
df["date"] = pd.to_datetime(df["date"])

df.to_csv("cleaned_data.csv", index=False)
