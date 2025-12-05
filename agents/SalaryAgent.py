from llm import ask_gemini
from tools.salary_tool import get_salary_info, analyze_raise

class SalaryAgent:

    @staticmethod
    def handle(user_message, employee_id=1, memory=None):
        info = get_salary_info(employee_id)

        context = memory.get_context() if memory else ""

        prompt = f"""
        You are an HR salary assistant.

        ### Conversation Memory ###
        {context}

        ### User Message ###
        {user_message}

        Employee salary: {info}

        Provide a natural helpful answer.
        """
        return ask_gemini(prompt)
