from agent.loop import run_agent


def test_loop_lookup_then_finish():
    scripted = iter(
        [
            {
                "action": "lookup_narrative_pattern",
                "arguments": {"name": "gauntlet"},
                "decision_summary": "Look up gauntlet.",
            },
            {
                "action": "finish",
                "arguments": {"answer": "Gauntlet — це лінійна структура."},
                "decision_summary": "Provide final answer.",
            },
        ]
    )

    state = run_agent(
        goal="Розкажи про gauntlet",
        decide=lambda goal, obs, step, max_steps: next(scripted),
        max_steps=6,
    )

    assert state.finished is True
    assert state.stop_reason == "finished"
    assert state.step == 2
    assert state.llm_calls == 2
    assert state.final_answer == "Gauntlet — це лінійна структура."
    assert len(state.observations) == 1
    assert state.observations[0].startswith("gauntlet: ")


def test_loop_stops_at_max_steps():
    def always_lookup(goal, obs, step, max_steps):
        return {
            "action": "lookup_narrative_pattern",
            "arguments": {"name": "time-cave"},
            "decision_summary": "Keep looking up.",
        }

    state = run_agent(goal="Loop forever", decide=always_lookup, max_steps=2)

    assert state.finished is False
    assert state.stop_reason == "max_steps"
    assert state.step == 2
    assert state.llm_calls == 2
    assert state.final_answer is None


def test_loop_recovers_from_invalid_action():
    scripted = iter(
        [
            {
                "action": "delete_save",
                "arguments": {},
                "decision_summary": "Invalid action.",
            },
            {
                "action": "finish",
                "arguments": {"answer": "Виправлено після помилки."},
                "decision_summary": "Recover and finish.",
            },
        ]
    )

    state = run_agent(
        goal="Test recovery",
        decide=lambda goal, obs, step, max_steps: next(scripted),
        max_steps=6,
    )

    assert state.finished is True
    assert state.stop_reason == "finished"
    assert state.step == 2
    assert state.observations[0].startswith("ERROR: ")
    assert state.trace[0]["error"] is not None
    assert state.final_answer == "Виправлено після помилки."
