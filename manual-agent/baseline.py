from agent.reasoning import GEMINI_MODEL, get_client


def one_shot_answer(goal: str) -> str:
    """Generate a single-turn baseline answer in Ukrainian without tools or loop."""
    client = get_client()
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=f"Відповідай українською мовою на запит:\n{goal}",
    )
    return response.text or ""
