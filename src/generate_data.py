import numpy as np
import pandas as pd

rng = np.random.default_rng(42)
N = 5000

def pick(values, probs):
    return rng.choice(values, size=N, p=probs)

df = pd.DataFrame({
    "patient_id": [f"P{i:05d}" for i in range(1, N + 1)],
    "age_group": pick(["0-17", "18-34", "35-49", "50-64", "65+"], [0.12, 0.26, 0.24, 0.2, 0.18]),
    "race_ethnicity": pick(["White", "Black", "Hispanic", "Asian", "Other"], [0.42, 0.22, 0.2, 0.09, 0.07]),
    "insurance_status": pick(["Private", "Medicare", "Medicaid", "Uninsured"], [0.38, 0.22, 0.27, 0.13]),
    "service_type": pick(["Primary Care", "Behavioral Health", "Maternal Health", "Chronic Care"], [0.4, 0.2, 0.15, 0.25]),
    "transportation_barrier": pick(["Yes", "No"], [0.22, 0.78]),
    "language_access": pick(["English", "Interpreter Needed"], [0.85, 0.15]),
})

df["appointment_completed"] = np.where(
    rng.random(N) < np.where(df["transportation_barrier"] == "Yes", 0.72, 0.9), "Yes", "No")
df["follow_up_completed"] = np.where(
    (df["appointment_completed"] == "Yes") & (rng.random(N) < 0.75), "Yes", "No")
df["outcome_status"] = rng.choice(["Improved", "Stable", "Worsened"], size=N, p=[0.5, 0.35, 0.15])

p_missing = (
    0.05
    + np.where(df["insurance_status"] == "Uninsured", 0.28, 0)
    + np.where(df["insurance_status"] == "Medicaid", 0.12, 0)
    + np.where(df["language_access"] == "Interpreter Needed", 0.10, 0)
    + np.where(df["transportation_barrier"] == "Yes", 0.08, 0)
)
df.loc[rng.random(N) < p_missing, "outcome_status"] = np.nan

for col, rate in [("race_ethnicity", 0.03), ("transportation_barrier", 0.06), ("language_access", 0.04)]:
    df.loc[rng.random(N) < rate, col] = np.nan

bad_idx = rng.choice(N, size=int(N * 0.015), replace=False)
bad_vals = ["primary care", "Prmary Care", "Behavioural Health", "chronic_care", "Unknown"]
df.loc[bad_idx, "service_type"] = rng.choice(bad_vals, size=len(bad_idx))

dupes = df.sample(int(N * 0.01), random_state=1)
df = pd.concat([df, dupes], ignore_index=True)

df.to_csv("data/missingcare_synthetic.csv", index=False)
print(df.shape)
print(df.isna().mean().round(3))