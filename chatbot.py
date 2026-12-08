from llm import ask_llm
import config


class Chatbot:
    def __init__(self):
        self.history = []
        self.previous_interaction_id = None
        self.model = config.MODEL

    def chat(self, user_message):
        self.history.append({"role": "user", "content": user_message})
        answer, self.previous_interaction_id, self.model = ask_llm(
            user_message, self.previous_interaction_id, self.model
        )
        self.history.append({"role": "assistant", "content": answer})
        return answer

    def reset(self):
        self.history = []
        self.previous_interaction_id = None
        self.model = config.MODEL