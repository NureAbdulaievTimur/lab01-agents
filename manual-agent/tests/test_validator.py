import pytest

from agent.errors import DecisionError
from agent.validator import validate_decision


def test_valid_lookup_decision():
    validate_decision(
        {
            "action": "lookup_narrative_pattern",
            "arguments": {"name": "time-cave"},
            "decision_summary": "Look up time-cave pattern.",
        }
    )


def test_valid_finish_decision():
    validate_decision(
        {
            "action": "finish",
            "arguments": {"answer": "Готова відповідь українською."},
        }
    )


@pytest.mark.parametrize(
    "bad_decision",
    [
        {"action": "delete_save", "arguments": {}},
        {"action": "lookup_narrative_pattern", "arguments": {}},
        {"action": "lookup_narrative_pattern", "arguments": {"name": 123}},
        {"action": "lookup_narrative_pattern"},
        {"action": "finish", "arguments": {"answer": "   "}},
    ],
)
def test_invalid_decisions_raise(bad_decision):
    with pytest.raises(DecisionError):
        validate_decision(bad_decision)
