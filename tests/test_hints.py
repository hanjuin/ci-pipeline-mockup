from tutor.hints import hint


def test_times_table_hint_mentions_groups():
    assert "groups" in hint("demo.l2.p1.q1")


def test_hint_never_reveals_the_answer():
    assert "8" not in hint("demo.l2.p1.q1")


def test_unknown_question_gets_a_safe_hint():
    assert hint("demo.l9.p9.q9") == "Let's look at the question again."
