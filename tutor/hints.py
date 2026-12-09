"""First-rung hint for a wrong answer: points at the method, never gives the answer."""
from __future__ import annotations

from tutor.content import get_question


def hint(question_id: str) -> str:
    q = get_question(question_id)
    if q is None:
        return "Let's look at the question again."
    if " x " in q["prompt"]:
        return "Try counting in groups."
    if "Convert" in q["prompt"]:
        return "How many whole ones fit inside?"
    return "Try counting on from the bigger number."
