from isitbetter import compare


def test_identical_lists_have_no_gain():
    r = compare([True, False] * 20, [True, False] * 20)
    assert r["gain"] == 0 and r["p"] == 1.0 and r["low"] <= 0 <= r["high"]


def test_clear_difference_is_detected():
    r = compare([True] * 38 + [False] * 2, [True] * 15 + [False] * 25)
    assert r["gain"] == 57.5 and r["p"] == 1 / 2001 and r["low"] > 0


def test_four_questions_carry_no_evidence():
    # Activity 2 of Chapter 1: every split of five 1s and three 0s has a gap of at least one answer
    r = compare([1, 1, 1, 0], [1, 0, 0, 1])
    assert r["gain"] == 25 and r["p"] == 1.0


def test_reproducible():
    a, b = [True, True, False, True, False], [False, True, False, False, True]
    assert compare(a, b) == compare(a, b)


def test_p_value_is_never_zero():
    assert compare([True] * 40, [False] * 40, n=500)["p"] == 1 / 501
