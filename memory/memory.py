import os
import pickle

class ConversationMemory:
    def __init__(self, employee_id, max_messages=20):
        self.employee_id = employee_id
        self.max_messages = max_messages
        self.messages = []

        # مسار حفظ الذاكرة لكل موظف
        self.path = os.path.join("memory", f"user_{self.employee_id}.pkl")
        os.makedirs("memory", exist_ok=True)
        self.load()

    def add(self, role, content):
        self.messages.append({"role": role, "content": content})
        if len(self.messages) > self.max_messages:
            self.messages.pop(0)
        self.save()

    def get_context(self):
        context = ""
        for m in self.messages:
            context += f"{m['role'].upper()}: {m['content']}\n"
        return context.strip()

    def save(self):
        with open(self.path, "wb") as f:
            pickle.dump(self.messages, f)

    def load(self):
        if os.path.exists(self.path):
            with open(self.path, "rb") as f:
                self.messages = pickle.load(f)
