"""
Хэсэг B: Hypothesis — шинж чанарт суурилсан тестүүд (calc.py-гийн толгойн СПЕЦИФИКАЦИ дээр).

Ашигласан шинж чанарын төрлүүд (Лекц 13-ын каталог):
  1. Гаралтын олонлог      — letter_grade ∈ {A,B,C,D,F}, scholarship ∈ {0,50,70,100}
  2. Муж / инвариант       — gpa ∈ [0, 4], total_score ∈ [0, 100]
  3. Алдааны гэрээ         — мужаас гадуур оролт → ValueError (total_score-д ТАЛБАР БҮРД)
  4. Монотон               — оноо өсөхөд үсгэн дүн муудахгүй; gpa өсөхөд тэтгэлэг буурахгүй
  5. Метаморф              — gpa нь жагсаалтын дарааллаас хамаарахгүй, давхарлахад өөрчлөгдөхгүй
"""
import pytest
from hypothesis import example, given, strategies as st

import calc

GRADE_ORDER = {"F": 0, "D": 1, "C": 2, "B": 3, "A": 4}
valid_scores = st.floats(min_value=0, max_value=100, allow_nan=False)

# total_score-ийн талбар бүрийн СПЕЦИФИКАЦИЙН муж
FIELDS = {"att": (0, 10), "lab": (0, 40), "quiz1": (0, 10), "quiz2": (0, 10), "exam": (0, 30)}


def valid_fields():
    return st.fixed_dictionaries({k: st.integers(lo, hi) for k, (lo, hi) in FIELDS.items()})


# ------------------------------------------------------------ 1. Гаралтын олонлог
@given(score=valid_scores)
def test_letter_grade_in_valid_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


@given(g=st.floats(0, 4), credits=st.integers(0, 40), violation=st.booleans())
def test_scholarship_in_valid_set(g, credits, violation):
    assert calc.scholarship(g, credits, violation) in {0, 50, 70, 100}


# ------------------------------------------------------------ 2. Муж / инвариант
@given(scores=st.lists(valid_scores, min_size=1, max_size=20))
def test_gpa_between_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


@given(f=valid_fields())
def test_total_score_between_0_and_100(f):
    assert 0 <= calc.total_score(**f) <= 100


@given(g=st.floats(0, 4), credits=st.integers(0, 40))
def test_scholarship_violation_always_zero(g, credits):
    assert calc.scholarship(g, credits, True) == 0


# ------------------------------------------------------------ 3. Алдааны гэрээ
@given(score=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100.001, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


@given(g=st.one_of(st.floats(max_value=-0.001, allow_nan=False), st.floats(min_value=4.001, allow_nan=False)),
       credits=st.integers(0, 40))
def test_scholarship_bad_gpa_raises(g, credits):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


@given(credits=st.integers(max_value=-1), g=st.floats(0, 4))
def test_scholarship_negative_credits_raises(credits, g):
    with pytest.raises(ValueError):
        calc.scholarship(g, credits, False)


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# total_score: НЭГ талбарыг спекийн мужаас гадуур (доод, дээд), бусдыг нь мужид нь
@given(f=valid_fields(), below=st.integers(min_value=1, max_value=1000))
@pytest.mark.parametrize("field", list(FIELDS))
def test_total_score_field_below_range_raises(field, f, below):
    f[field] = FIELDS[field][0] - below
    with pytest.raises(ValueError):
        calc.total_score(**f)


# B2: Hypothesis-ийн олсон хамгийн жижиг сөрөг жишээг @example-ээр ТОГТООВ.
# lab=41 (40+1) үед спецификаци ValueError шаарддаг ч код "lab > 50" гэж шалгаж
# 41 оноо хүлээн авдаг — нуугдсан алдаа. calc.py-г засахгүй тул xfail(strict=True).
LAB_BUG = pytest.mark.xfail(strict=True, reason="calc.py: lab-ийн дээд зааг 50 (спец: 40) — 41..50 ValueError өгөхгүй")


@given(f=valid_fields(), above=st.integers(min_value=1, max_value=1000))
@example(f={"att": 0, "lab": 0, "quiz1": 0, "quiz2": 0, "exam": 0}, above=1)
@pytest.mark.parametrize("field", [pytest.param(k, marks=LAB_BUG) if k == "lab" else k for k in FIELDS])
def test_total_score_field_above_range_raises(field, f, above):
    f[field] = FIELDS[field][1] + above
    with pytest.raises(ValueError):
        calc.total_score(**f)


# ------------------------------------------------------------ 4. Монотон
@given(a=valid_scores, b=valid_scores)
def test_letter_grade_monotonic(a, b):
    lo, hi = sorted((a, b))
    assert GRADE_ORDER[calc.letter_grade(lo)] <= GRADE_ORDER[calc.letter_grade(hi)]


@given(g1=st.floats(0, 4), g2=st.floats(0, 4), credits=st.integers(0, 40))
def test_scholarship_monotonic_in_gpa(g1, g2, credits):
    lo, hi = sorted((g1, g2))
    assert calc.scholarship(lo, credits, False) <= calc.scholarship(hi, credits, False)


# ------------------------------------------------------------ 5. Метаморф
@given(scores=st.lists(valid_scores, min_size=1, max_size=20), data=st.data())
def test_gpa_order_independent(scores, data):
    shuffled = data.draw(st.permutations(scores))
    assert calc.gpa(shuffled) == pytest.approx(calc.gpa(scores))


@given(scores=st.lists(valid_scores, min_size=1, max_size=20))
def test_gpa_duplicate_list_unchanged(scores):
    assert calc.gpa(scores + scores) == pytest.approx(calc.gpa(scores))
