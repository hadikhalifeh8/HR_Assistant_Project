import pandas as pd
from pathlib import Path

DATA_DIR = Path(__file__).resolve().parents[1] / "data"

def get_employee(employee_id: int):
    df = pd.read_csv(DATA_DIR / "employees.csv")
    row = df[df["employee_id"] == employee_id]
    if row.empty:
        return None
    return row.iloc[0].to_dict()

def check_leave_balance(employee_id: int):
    emp = get_employee(employee_id)
    if emp is None:
        return {"error": "Employee not found"}
    return {"employee_id": emp["employee_id"], "name": emp["name"], "annual_leave_balance": int(emp["annual_leave_balance"])}

def request_leave(employee_id: int, days: int, reason: str = ""):
    emp = get_employee(employee_id)
    if emp is None:
        return {"error": "Employee not found"}
    balance = int(emp["annual_leave_balance"])
    if days <= 0:
        return {"error": "Invalid days"}
    if days > balance:
        return {"status":"rejected", "message": f"Insufficient leave balance ({balance} days)."}
    new_balance = balance - days
    return {"status":"accepted", "message": f"Leave requested for {days} days. Remaining balance would be {new_balance} days (simulation)."}

def get_leave_policy():
    return """
    - Annual leave: 21 days
    - Sick leave: 15 days
    - Emergency leave: 7 days
    - Must request leave 3 days in advance.
    """
