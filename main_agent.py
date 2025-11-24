class MainAgent:
    def handle_message(self, user_input: str):
        return {"response": "This is a placeholder response for: " + user_input}

def run_agent(user_input: str):
    agent = MainAgent()
    result = agent.handle_message(user_input)
    return result["response"]
