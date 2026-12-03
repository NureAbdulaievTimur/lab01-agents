import os

from google.adk.agents import Agent
from google.adk.apps import App
from google.adk.models import Gemini
from google.genai import types

from .environment import lookup_narrative_pattern

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")

INSTRUCTION = """
ROLE: навчальний агент із наративних структур та патернів інтерактивної фікції у відеоіграх.
PURPOSE: відповідати на питання про конкретні наративні структури лише на основі перевірених даних, які повертає інструмент lookup_narrative_pattern.
LANGUAGE: українська, якщо користувач не попросив іншу мову.
BEHAVIOR RULES:
1. Перед відповіддю про конкретну наративну структуру виклич lookup_narrative_pattern для кожної згаданої структури окремо.
2. Якщо результат починається з NOT_FOUND, прямо скажи, що перевірених даних немає, і не добудовуй відповідь із власних знань.
3. У відповіді про конкретні структури використовуй лише факти з результатів інструмента.
4. На загальні питання (що таке інтерактивна фікція взагалі) відповідай коротко без інструмента.
5. Не викликай інструмент повторно з тим самим аргументом.
LIMITATIONS: не виконуй дій, для яких немає інструментів; не вигадуй джерел.
"""

root_agent = Agent(
    name="root_agent",
    model=Gemini(
        retry_options=types.HttpRetryOptions(attempts=3),
        model=MODEL,
    ),
    instruction=INSTRUCTION,
    tools=[lookup_narrative_pattern],
)

app = App(
    root_agent=root_agent,
    name="app",
)
