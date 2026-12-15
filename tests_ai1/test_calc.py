"""
AI 1: Claude Opus 5.5 (claude.ai) — prompts/ai1.md-ийн 1-р prompt-ын хариулт.
Спецификаци: calc.py-гийн толгойн docstring.
"""
import pytest

import calc


# ---------------------------------------------------------------- letter_grade
@pytest.mark.parametrize("score, expected", [
    (100, "A"), (90, "A"),
    (89.99, "B"), (80, "B"),
    (79.99, "C"), (70, "C"),
    (69.99, "D"), (60, "D"),
    (59.99, "F"), (0, "F"),
])
def test_letter_grade_boundaries(score, expected):
    assert calc.letter_grade(score) == expected


@pytest.mark.parametrize("score", [-0.01, -1])
def test_letter_grade_below_zero_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# ---------------------------------------------------------------- gpa
@pytest.mark.parametrize("scores, expected", [
    ([95], 4.0),
    ([95, 85], 3.5),
    ([95, 85, 75, 65, 55], 2.0),
    ([50, 40], 0.0),
])
def test_gpa_average(scores, expected):
    assert calc.gpa(scores) == pytest.approx(expected)


# ---------------------------------------------------------------- scholarship
@pytest.mark.parametrize("g, credits, violation, expected", [
    (3.8, 15, False, 100),
    (4.0, 20, False, 100),
    (3.8, 14, False, 70),     # кредит дутуу → дараагийн шат
    (3.79, 15, False, 70),
    (3.4, 12, False, 70),
    (3.4, 11, False, 50),
    (3.39, 12, False, 50),
    (3.0, 0, False, 50),
    (2.99, 30, False, 0),
    (4.0, 30, True, 0),       # зөрчилтэй
])
def test_scholarship_tiers(g, credits, violation, expected):
    assert calc.scholarship(g, credits, violation) == expected


@pytest.mark.parametrize("g", [-0.1, 4.1])
def test_scholarship_gpa_out_of_range_raises(g):
    with pytest.raises(ValueError):
        calc.scholarship(g, 15, False)


# ---------------------------------------------------------------- total_score
@pytest.mark.parametrize("args, expected", [
    ((0, 0, 0, 0, 0), 0),
    ((10, 40, 10, 10, 30), 100),
    ((8, 32, 7, 9, 21), 77),
])
def test_total_score_sum(args, expected):
    assert calc.total_score(*args) == expected


@pytest.mark.parametrize("args", [
    (-1, 0, 0, 0, 0), (11, 0, 0, 0, 0),      # ирц
    (0, -1, 0, 0, 0),                        # лаб
    # ОЮУТАН: AI алдаа олсон (код спекийг зөрчсөн) — устгахгүй, xfail-ээр тэмдэглэв
    pytest.param((0, 41, 0, 0, 0), marks=pytest.mark.xfail(
        strict=True, reason="calc.py: lab > 50 гэж шалгадаг, спец 0-40 — 41 ValueError өгөхгүй")),
    (0, 0, -1, 0, 0), (0, 0, 11, 0, 0),      # сорил 1
    (0, 0, 0, -1, 0), (0, 0, 0, 11, 0),      # сорил 2
    (0, 0, 0, 0, -1), (0, 0, 0, 0, 31),      # шалгалт
])
def test_total_score_out_of_range_raises(args):
    with pytest.raises(ValueError):
        calc.total_score(*args)


# ---------------------------------------------------------------- Давталт 1 (coverage Missing: 41)
# prompts/ai1.md-ийн 2-р prompt: "calc.py-гийн 41-р мөр (gpa хоосон жагсаалт) хамрагдаагүй"
def test_gpa_empty_list_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


@pytest.mark.parametrize("score", [100.01, 101])
def test_letter_grade_above_100_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


def test_gpa_invalid_score_raises():
    with pytest.raises(ValueError):
        calc.gpa([95, 105])


@pytest.mark.parametrize("credits", [-1, -15])
def test_scholarship_negative_credits_raises(credits):
    with pytest.raises(ValueError):
        calc.scholarship(3.9, credits, False)
