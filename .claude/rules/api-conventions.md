# Anthropic API Conventions

- Default model: `claude-opus-4-8` — do not downgrade without explicit user instruction
- Always use `thinking: {"type": "adaptive"}` for any non-trivial request
- Always stream via `self.client.messages.stream(**kwargs)` and call `.get_final_message()`
- Extract text from response with: `next(block.text for block in msg.content if block.type == "text")`
- `load_dotenv()` is called at module import in `agent.py` — do not add it elsewhere
- The Anthropic client is instantiated once in `AIAgent.__init__` as `self.client`
