# agent.py: המוח. נתונים, כלים והלולאה של ה-Agent.
# בלי input() ובלי print(): הוא מקבל טקסט ומחזיר תשובה, ולא יודע איזה מסך מציג אותה.

import datetime
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types

import my_bot

env_path = Path(__file__).resolve().parent / ".env"
load_dotenv(dotenv_path=env_path, override=True)

if not os.getenv("GEMINI_API_KEY"):
    raise ValueError("GEMINI_API_KEY לא נמצא בקובץ .env")

MODEL = "gemini-3.5-flash-lite"
PRICE_IN = 0.10    # $ per 1 million input tokens
PRICE_OUT = 0.40   # $ per 1 million output tokens
MAX_ROUNDS = 5     # a safety limit, every round is another paid API call


# ---------------------------------------------------------------- the tools
# The course data. TEACHER: update the dates before class.
LESSONS = {
    1: {"topic": "Prompts, tokens and LLMs", "date": "2026-11-03", "homework_due": "2026-11-10"},
    2: {"topic": "LLM APIs", "date": "2026-11-10", "homework_due": "2026-11-17"},
    3: {"topic": "Function Calling", "date": "2026-11-17", "homework_due": "2026-11-24"},
    4: {"topic": "To be announced", "date": "2026-11-24", "homework_due": "2026-12-01"},
}


# The docstring and the type hints are what the model "sees". Not the code inside.
def get_today() -> str:
    """Returns today's date and weekday, for example 2026-11-17, Tuesday.
    Use it for any question about today, this week, or how many days are left."""
    return datetime.date.today().strftime("%Y-%m-%d, %A")


def get_lesson_info(lesson: int) -> dict:
    """Returns the topic, the date and the homework deadline of one course lesson.
    lesson is the lesson number: 1, 2, 3 or 4."""
    info = LESSONS.get(int(lesson))      # int(): the model may send 3.0 instead of 3
    if info is None:
        return {"error": f"There is no lesson {lesson}. Lessons are 1 to {len(LESSONS)}."}
    return info


# The Agent's toolbox: the name the LLM asks for -> the Python function we run.
TOOLS = {"get_today": get_today, "get_lesson_info": get_lesson_info}


def run_tool(call):
    """Runs one tool the LLM asked for, and never crashes on it.
    Returns the part to send back to the LLM, and a record for the screen."""
    func = TOOLS.get(call.name)
    if func is None:
        result = {"error": f"Unknown tool: {call.name}"}
    else:
        try:
            result = func(**call.args)
        except Exception as e:
            result = {"error": str(e)}
    part = types.Part.from_function_response(name=call.name, response={"result": result})
    record = {"name": call.name, "args": dict(call.args), "result": result}
    return part, record
# -------------------------------------------------------------------------------


# SSL verification is disabled for httpx (as in session 3)
http_options = types.HttpOptions(client_args={"verify": False})
client = genai.Client(http_options=http_options)
config = types.GenerateContentConfig(
    system_instruction=my_bot.SYSTEM,
    tools=list(TOOLS.values()),
    automatic_function_calling=types.AutomaticFunctionCallingConfig(disable=True),  # we run the loop
)


def call_llm(history):
    """One API call with the whole history. Returns the response and its cost."""
    r = client.models.generate_content(model=MODEL, contents=history, config=config)
    u = r.usage_metadata
    cost = (u.prompt_token_count or 0) * PRICE_IN / 1_000_000 \
        + (u.candidates_token_count or 0) * PRICE_OUT / 1_000_000
    return r, cost


def ask(history, text):
    """The brain. Gets the conversation so far (a list, updated in place) and the new text.
    Returns a dict: answer, tools (what ran), calls (API calls), cost ($).
    On error: undoes the whole turn in history, and raises the error."""
    turn_start = len(history)
    history.append({"role": "user", "parts": [{"text": text}]})
    tools_used = []

    try:
        r, turn_cost = call_llm(history)
        calls = 1

        # The Agent loop. As long as the LLM asks for tools, we run them.
        rounds = 0
        while r.function_calls and rounds < MAX_ROUNDS:
            rounds += 1
            history.append(r.candidates[0].content)                    # 1 the LLM's request, as is
            results = [run_tool(call) for call in r.function_calls]    # 2 the Agent runs each tool
            parts = [part for part, _ in results]
            tools_used += [record for _, record in results]
            history.append(types.Content(role="user", parts=parts))   # 3 the results go back
            r, cost = call_llm(history)
            turn_cost += cost
            calls += 1
    except Exception:
        del history[turn_start:]   # remove the whole turn, so we can try again
        raise

    answer = r.text or "(empty answer)"                                # 4 no more requests
    history.append(r.candidates[0].content if r.candidates else
                   {"role": "model", "parts": [{"text": answer}]})
    return {"answer": answer, "tools": tools_used, "calls": calls, "cost": turn_cost}