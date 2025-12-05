# agents/LeaveAgent.py
from llm import ask_gemini
from tools.leave_tool import check_leave_balance, request_leave, get_leave_policy
import re

class LeaveAgent:

    @staticmethod
    def handle(user_message, employee_id=1, memory=None):
        text = user_message.lower()
        result = None  # ← ضروري

        # 1) إذا المستخدم سأل عن الرصيد
        if "balance" in text or "remaining leave" in text or "رصيد" in text:
            result = check_leave_balance(employee_id)

        # 2) إذا طلب إجازة
        # استخراج عدد الأيام
        days_match = re.search(r"(\d+)\s*day", text)
        if "apply for leave" in text or "leave" in text:
            if days_match:
                days = int(days_match.group(1))
                result = request_leave(employee_id, days)
            else:
                result = {"error": "Please specify number of days."}

        # 3) fallback
        if result is None:
            result = {"note": "No leave-related intent detected."}

        # Memory
        context = memory.get_context() if memory else ""

        prompt = f"""
You are an HR leave assistant.

### Conversation Memory ###
{context}

### User Message ###
{user_message}

### Leave Result ###
{result}

### Company Leave Policy ###
{get_leave_policy()}

Answer in a friendly and helpful way.
"""

        return ask_gemini(prompt)
