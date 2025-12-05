import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def get_salary_info(employee_id: int):
    df = pd.read_csv(DATA_DIR / "employees.csv")
    row = df[df["employee_id"] == employee_id]
    if row.empty:
        return {"error": "Employee not found"}
    return {"salary": int(row.iloc[0]["salary"])}

def analyze_raise(current_salary: int):
    avg_salary = 1200  # افتراضي
    if current_salary < avg_salary:
        return "Your salary is below average. You have a strong case for a raise."
    else:
        return "Your salary is at or above average. A raise request depends on performance."
