from flask import Flask, render_template, request, redirect, url_for, session, flash, jsonify
import pandas as pd
from agents.RouterAgent import RouterAgent
from memory.memory import ConversationMemory

app = Flask(__name__)
app.secret_key = "supersecret"

DATA_DIR = "data"
memory_dict = {}

# ---------- LOGIN ----------
@app.route("/", methods=["GET", "POST"])
@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        emp_id = int(request.form["employee_id"])
        df = pd.read_csv(f"{DATA_DIR}/employees.csv")
        row = df[df["employee_id"] == emp_id]
        if row.empty:
            flash("Employee ID not found!")
            return render_template("login.html")
        user_name = row.iloc[0]["name"]
        session["employee_id"] = emp_id
        session["user_name"] = user_name
        memory_dict[emp_id] = ConversationMemory(emp_id)
        flash("Login successful!")
        return redirect(url_for("chat"))
    return render_template("login.html")

# ---------- CHAT ----------
@app.route("/chat")
def chat():
    if "employee_id" not in session:
        return redirect(url_for("login"))
    return render_template("chat.html", user_name=session["user_name"])

# ---------- CHAT MESSAGE ----------
@app.route("/chat_message", methods=["POST"])
def chat_message():
    if "employee_id" not in session:
        return jsonify({"response": "Please login first."})
    emp_id = session["employee_id"]
    memory = memory_dict.get(emp_id)
    data = request.get_json()
    user_message = data["message"]
    memory.add("user", user_message)
    response = RouterAgent.handle(user_message, employee_id=emp_id, memory=memory)
    memory.add("assistant", response)
    return jsonify({"response": response})

if __name__ == "__main__":
    app.run(debug=True)
