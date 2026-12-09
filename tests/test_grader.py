from tutor.grader import grade


def test_whole_numbers():
    assert grade("5", "5")
    assert not grade("6", "5")


def test_fraction_forms_are_equal_by_value():
    assert grade("7/4", "1 3/4")
    assert grade("6 ÷ 3", "2")


def test_unreadable_answer_is_wrong_not_a_crash():
    assert not grade("banana", "5")
