import anthropic
from dotenv import load_dotenv

load_dotenv()


class AIAgent:
    def __init__(self, name: str = "agent", model: str = "claude-opus-4-8"):
        self.name = name
        self.model = model
        self.client = anthropic.Anthropic()

    def chat(self, prompt: str, system: str = "") -> str:
        kwargs = {
            "model": self.model,
            "max_tokens": 8096,
            "thinking": {"type": "adaptive"},
            "messages": [{"role": "user", "content": prompt}],
        }
        if system:
            kwargs["system"] = system

        with self.client.messages.stream(**kwargs) as stream:
            msg = stream.get_final_message()
            return next(block.text for block in msg.content if block.type == "text")

    def act(self, observation):
        raise NotImplementedError("act() must be implemented by subclasses")
