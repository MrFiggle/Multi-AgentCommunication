# Testing

- Test runner: `pytest` (run from project root with venv active)
- Unit tests in `tests/` test initialization and logic only — do not mock the Anthropic client
- Integration tests that make real API calls require `ANTHROPIC_API_KEY` set in `.env`
- `tests/test_agent.py` path-patches `sys.path` manually — keep this pattern for new test files
