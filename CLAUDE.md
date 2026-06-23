# Multi-AgentCommunication

Python AI agent project using the Anthropic Claude API.

## Commands

```bash
# Activate virtual environment (required before anything else)
source .venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the agent CLI
python -m src.ai_agent.cli

# Run tests
pytest
```

## Architecture

- `src/ai_agent/agent.py` — `AIAgent` base class; holds the Anthropic client and `chat()` method
- `src/ai_agent/cli.py` — CLI entry point
- `agents/` — subclasses of `AIAgent` for specific use cases (e.g. `SampleAgent`)
- `tests/` — pytest tests

Subclass `AIAgent` in `agents/` and override `act(observation)` to build a new agent. Call `self.chat(prompt)` to invoke Claude.

## Environment

API key lives in `.env` as `ANTHROPIC_API_KEY`. `load_dotenv()` is called at import time in `agent.py` — no manual loading needed.

## Gotchas

- `models/` does not exist — this is an API-based project; no local model weights are used.
- The venv must be activated before running any Python command or `pip install`.
- Claude Pro (claude.ai subscription) does not include API access — API credits are separate and purchased at console.anthropic.com.
