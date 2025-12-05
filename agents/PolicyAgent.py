from llm import ask_gemini
from tools.policy_tool import search_policy

class PolicyAgent:

    @staticmethod
    def handle(user_message, memory=None):
        rules = search_policy(user_message)

        context = memory.get_context() if memory else ""

        prompt = f"""
        You are an HR policy assistant.

        ### Memory ###
        {context}

        ### User ###
        {user_message}

        ### Policy ###
        {rules}

        Provide a concise and helpful answer.
        """
        return ask_gemini(prompt)


