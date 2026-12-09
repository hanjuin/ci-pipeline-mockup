"""Golden set: the answers the store MUST return. CI fails below 95%."""
from tutor.content import get_question
from tutor.grader import grade

GOLDEN = {
    "demo.l1.p1.q1": "5",
    "demo.l1.p1.q2": "8",
    "demo.l2.p1.q1": "8",
    "demo.l3.p1.q1": "7/4",
    "demo.l3.p1.q2": "2 1/4",
    "demo.l3.p1.q3": "1/4",
}


def test_golden_set_accuracy_at_least_95_percent():
    hits = sum(1 for qid, want in GOLDEN.items() if (q := get_question(qid)) and grade(want, q["expected"]))
    accuracy = hits / len(GOLDEN)
    print(f"golden accuracy {accuracy:.0%} ({hits}/{len(GOLDEN)})")
    assert accuracy >= 0.95
