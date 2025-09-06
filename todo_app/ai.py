import os
from typing import List
import openai
from dotenv import load_dotenv

load_dotenv()  # Make sure this is called before using os.getenv

def can_use_ai() -> bool:
    return bool(os.getenv("OPENAI_API_KEY"))

def generate_subtasks(goal: str) -> List[str]:
    if not can_use_ai():
        return []

    openai.api_key = os.getenv("OPENAI_API_KEY")

    prompt = (
        "Break the user's goal into 6-10 short, actionable subtasks. "
        "Return a plain bullet list without numbering, one subtask per line. "
        f"Goal: {goal}"
    )

    try:
        response = openai.ChatCompletion.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a practical planning assistant."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.4,
        )
        text = response.choices[0].message.content.strip()
        lines = [l.strip("•- ").strip() for l in text.splitlines() if l.strip()]
        return [l for l in lines if l]
    except Exception as e:
        return [f"(AI error: {e})"]
