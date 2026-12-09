import json

from scripts.validate_content import problems
from tutor.content import CONTENT_FILE, get_question, load


def test_content_file_is_valid():
    assert problems(json.loads(CONTENT_FILE.read_text())) == []


def test_lookup_by_stable_id():
    q = get_question("demo.l3.p1.q1")
    assert q["expected"] == "1 3/4"


def test_unknown_id_returns_none():
    assert get_question("demo.l9.p9.q9") is None


def test_ids_are_unique():
    doc = json.loads(CONTENT_FILE.read_text())
    assert len(load()) == len(doc["questions"])
