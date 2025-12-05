import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def search_policy(user_input: str):
    df = pd.read_csv(DATA_DIR / "policies.csv")
    text = user_input.lower()

    if "working hours" in text or "hours" in text or "دوام" in text:
        return df[df["policy_key"]=="working_hours"]["answer"].values[0]

    if "labor" in text or "قانون" in text:
        return df[df["policy_key"]=="labor_laws"]["answer"].values[0]

    return None
