from src.ai_agent.agent import AIAgent


class SampleAgent(AIAgent):
    def act(self, observation):
        response = self.chat(str(observation))
        return {"action": "respond", "response": response}
