import json
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

from agent.errors import DecisionError

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

GEMINI_MODEL = os.getenv("GEMINI_MODEL", "gemini-2.5-flash")

_client: genai.Client | None = None

AGENT_INSTRUCTION = """You are an Interactive Fiction narrative-structure research agent operating in an Observe-Reason-Act-Evaluate loop.

You MUST respond with a single valid JSON object ONLY (no markdown fences, no extra text) matching this schema:
{
  "action": "lookup_narrative_pattern | finish",
  "arguments": { ... },
  "decision_summary": "one short sentence explaining why you chose this action"
}

Available actions and their required arguments:
1. "lookup_narrative_pattern": {"name": "<pattern-id>"}
   Use this to retrieve verified information about a specific narrative pattern (e.g., "time-cave", "gauntlet", "branch-and-bottleneck", "loop-and-grow", "sorting-hat", "storylets", "parser-fiction").
2. "finish": {"answer": "<final answer in Ukrainian>"}
   Use this when you have enough verified observations to answer the user's goal, or when the requested pattern was NOT_FOUND.

Rules:
- Write the final "answer" in Ukrainian.
- Only use facts from VERIFIED OBSERVATIONS when describing specific narrative patterns.
- If an observation starts with NOT_FOUND, do NOT invent or guess information about that pattern; clearly state that it is not in the knowledge base.
- If an observation starts with ERROR, read the error message and fix your previous decision.
- Do NOT repeat identical lookups that have already been performed in VERIFIED OBSERVATIONS.
- For general questions about Interactive Fiction that do not ask about a specific pattern, you may answer briefly using "finish" directly.
"""


def get_client() -> genai.Client:
    """Lazily initialize and return the Google GenAI client."""
    global _client
    if _client is None:
        _client = genai.Client()
    return _client


def build_observation(goal: str, observations: list[str], step: int, max_steps: int) -> str:
    """Format the current goal, step counter, and verified observations for the model."""
    obs_text = "\n".join(f"- {obs}" for obs in observations) if observations else "(none yet)"
    return (
        f"GOAL: {goal}\n"
        f"STEP: {step + 1} / {max_steps}\n"
        f"VERIFIED OBSERVATIONS:\n{obs_text}\n"
    )


def parse_decision(text: str) -> dict:
    """Parse raw model JSON text into a decision dictionary."""
    try:
        data = json.loads(text)
    except json.JSONDecodeError as exc:
        raise DecisionError(f"Invalid JSON from model: {exc}") from exc

    if not isinstance(data, dict):
        raise DecisionError("Model response must be a JSON object.")
    return data


def get_decision(goal: str, observations: list[str], step: int, max_steps: int) -> dict:
    """Request the next structured JSON decision from Gemini."""
    client = get_client()
    prompt = build_observation(goal, observations, step, max_steps)
    response = client.models.generate_content(
        model=GEMINI_MODEL,
        contents=prompt,
        config=types.GenerateContentConfig(
            system_instruction=AGENT_INSTRUCTION,
            response_mime_type="application/json",
        ),
    )
    raw_text = response.text or ""
    return parse_decision(raw_text)
