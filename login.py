# import gradio as gr
# import pandas as pd
# from pathlib import Path
# import subprocess
# import sys
# import os

# DATA_DIR = Path(__file__).resolve().parent / "data"

# def login(employee_id_input):
#     try:
#         employee_id = int(employee_id_input)
#         df = pd.read_csv(DATA_DIR / "employees.csv")
#         row = df[df["employee_id"] == employee_id]
#         if row.empty:
#             return "Employee ID not found."

#         user_name = row.iloc[0]["name"]

#         # تشغيل main.py في نفس المتصفح
#         script_path = os.path.join(os.getcwd(), "main.py")
#         subprocess.Popen([sys.executable, script_path, str(employee_id), user_name])

#         return f"Login successful! Welcome {user_name}."
#     except Exception as e:
#         return f"Error: {str(e)}"

# with gr.Blocks() as demo:
#     gr.Markdown("## HR Assistant Login")
#     employee_id_input = gr.Textbox(label="Enter your Employee ID", placeholder="1, 2, 3…")
#     login_btn = gr.Button("Login")
#     login_msg = gr.Label()

#     login_btn.click(fn=login, inputs=employee_id_input, outputs=login_msg)
#     employee_id_input.submit(fn=login, inputs=employee_id_input, outputs=login_msg)  # press Enter

# demo.launch(share=False, inbrowser=True)
