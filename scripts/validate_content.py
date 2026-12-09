"""Content gate: run in CI so a broken answer key can never reach main."""
from __future__ import annotations

import json
import re
import sys
from fractions import Fraction
from pathlib import Path

ORIGINS = {"computed", "tutor_verified", "authored"}
ID = re.compile(r"^[a-z]+\.l\d+\.p\d+\.q\d+$")


def problems(doc: dict) -> list[str]:
    out, seen = [], set()
    for q in doc.get("questions", []):
        qid = q.get("id", "?")
        if not ID.match(qid):
            out.append(f"{qid}: id does not match <set>.l<level>.p<page>.q<n>")
        if qid in seen:
            out.append(f"{qid}: duplicate id")
        seen.add(qid)
        if q.get("origin") not in ORIGINS:
            out.append(f"{qid}: origin must be one of {sorted(ORIGINS)}")
        if not str(q.get("expected", "")).strip():
            out.append(f"{qid}: no expected answer")
        m = re.fullmatch(r"(\d+) ([+x]) (\d+)", q.get("prompt", ""))
        if m and q.get("origin") == "computed":
            a, op, b = int(m[1]), m[2], int(m[3])
            want = a + b if op == "+" else a * b
            if Fraction(str(q["expected"])) != want:
                out.append(f"{qid}: '{q['prompt']}' should be {want}, file says {q['expected']}")
    return out


if __name__ == "__main__":
    path = Path(sys.argv[1] if len(sys.argv) > 1 else "content/questions.json")
    found = problems(json.loads(path.read_text()))
    for p in found:
        print("ERROR", p)
    print(f"{len(found)} problem(s) in {path}")
    sys.exit(1 if found else 0)
