"""Question store: loads the content file and looks questions up by stable ID."""
from __future__ import annotations

import json
from pathlib import Path

CONTENT_FILE = Path(__file__).resolve().parent.parent / "content" / "questions.json"


def load(path: Path = CONTENT_FILE) -> dict[str, dict]:
    doc = json.loads(path.read_text())
    return {q["id"]: q for q in doc["questions"]}


def get_question(question_id: str, questions: dict[str, dict] | None = None) -> dict | None:
    questions = load() if questions is None else questions
    return questions.get(question_id)
