"""Grades a learner's answer against the expected answer. Grading is code, never a model."""
from __future__ import annotations

import re
from fractions import Fraction


def _value(text: str) -> Fraction | None:
    text = re.sub(r"\s*[÷/]\s*", "/", str(text).strip())
    try:
        if " " in text:
            whole, frac = text.split(" ", 1)
            return Fraction(int(whole)) + Fraction(frac)
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        return None


def grade(answer: str, expected: str) -> bool:
    got, want = _value(answer), _value(expected)
    return got is not None and got == want
