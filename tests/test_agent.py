import os
import sys
import pathlib

# Ensure package import works during tests
# Test note - This is a workaround to ensure that the package can be imported correctly during testing. It adds the root directory of the project to the system path if it's not already present. This allows the test to import the AIAgent class from the src.ai_agent.agent module without any import errors.
ROOT = pathlib.Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from src.ai_agent.agent import AIAgent


def test_agent_init():
    a = AIAgent("t")
    assert a.name == "t"
