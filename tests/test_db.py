"""Talks to a real Postgres. CI starts one as a service container; locally it skips without DATABASE_URL."""
import os

import pytest

psycopg = pytest.importorskip("psycopg")
URL = os.environ.get("DATABASE_URL")
pytestmark = pytest.mark.skipif(not URL, reason="DATABASE_URL not set")


def test_attempt_is_saved_against_stable_question_id():
    with psycopg.connect(URL) as conn:
        conn.execute("CREATE TABLE IF NOT EXISTS attempts (question_id TEXT, content_version INT, correct BOOL)")
        conn.execute("INSERT INTO attempts VALUES ('demo.l3.p1.q1', 1, true)")
        row = conn.execute("SELECT question_id, content_version FROM attempts").fetchone()
    assert row == ("demo.l3.p1.q1", 1)
