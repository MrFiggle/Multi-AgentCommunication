import os
import sys
import pathlib

# Ensure package import works during tests
ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ai_agent.agent import AIAgent


def test_agent_init():
    a = AIAgent("t")
    assert a.name == "t"
