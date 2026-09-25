import pandas as pd
import numpy as np

df = pd.read_csv("Data_MLB_2025_StatcastPostseason_PitchByPitch_20251102a (1).csv")

df["pitching_team"] = np.where(
    df["inning_topbot"] == "Top",
    df["home_team"],   # home team pitches in top half
    df["away_team"]    # away team pitches in bottom half
)

blue_jays_pitching = df[df["pitching_team"] == "TOR"].copy()

df["pitching_team"] = df.apply(
    lambda row: row["home_team"]
    if row["inning_topbot"] == "Top"
    else row["away_team"],
    axis=1
)

blue_jays = df[df["pitching_team"] == "TOR"]
blue_jays.to_csv("blue_jays_pitching.csv", index=False)
