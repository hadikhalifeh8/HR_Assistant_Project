from agents.LeaveAgent import LeaveAgent
from agents.SalaryAgent import SalaryAgent
from agents.PolicyAgent import PolicyAgent
from llm import ask_gemini

class RouterAgent:

    @staticmethod
    def determine_intent(user_message):
        prompt = f"""
        You are an HR assistant intent classifier.
        Classify the user message into EXACTLY one of the following intents:
        - leave_request
        - salary_query
        - policy_question
        User message: "{user_message}"
        ONLY return one of the intents without explanation.
        """
        intent = ask_gemini(prompt).strip()
        return intent

    @staticmethod
    def handle(user_message, employee_id=None, memory=None):
        intent = RouterAgent.determine_intent(user_message)

        if intent == "leave_request":
            return LeaveAgent.handle(user_message, employee_id, memory)

        elif intent == "salary_query":
            return SalaryAgent.handle(user_message, employee_id, memory)

        elif intent == "policy_question":
            return PolicyAgent.handle(user_message, memory)

        else:
            return "Sorry, I could not understand your request."
