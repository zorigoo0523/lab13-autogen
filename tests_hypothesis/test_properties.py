import pytest
from hypothesis import example, given, settings, strategies as st

import calc

S = settings(max_examples=300, deadline=None)

# Спекийн хүчинтэй мужууд
ATT = st.integers(0, 10)
LAB = st.integers(0, 40)
QUIZ = st.integers(0, 10)
EXAM = st.integers(0, 30)
LIMITS = [(0, 10), (0, 40), (0, 10), (0, 10), (0, 30)]  # att, lab, quiz1, quiz2, exam
RANK = {"A": 4, "B": 3, "C": 2, "D": 1, "F": 0}


# 1. Гаралтын олонлог: letter_grade
@S
@given(score=st.floats(min_value=0, max_value=100))
def test_letter_grade_in_set(score):
    assert calc.letter_grade(score) in {"A", "B", "C", "D", "F"}


# 2. Алдааны гэрээ: letter_grade мужаас гадуур
@S
@given(score=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                       st.floats(min_value=100.001, allow_nan=False, allow_infinity=False)))
def test_letter_grade_out_of_range_raises(score):
    with pytest.raises(ValueError):
        calc.letter_grade(score)


# 3. Монотон: оноо өсөхөд үсгэн дүн муудахгүй
@S
@given(a=st.floats(0, 100), b=st.floats(0, 100))
def test_letter_grade_monotonic(a, b):
    lo, hi = min(a, b), max(a, b)
    assert RANK[calc.letter_grade(lo)] <= RANK[calc.letter_grade(hi)]


# 4. Муж/инвариант: gpa 0..4 хооронд; хоосон бол ValueError
@S
@given(scores=st.lists(st.floats(0, 100), min_size=1, max_size=20))
def test_gpa_between_0_and_4(scores):
    assert 0 <= calc.gpa(scores) <= 4


def test_gpa_empty_raises():
    with pytest.raises(ValueError):
        calc.gpa([])


# 5. Метаморф: зөрчилтэй бол тэтгэлэг үргэлж 0
@S
@given(g=st.floats(0, 4), c=st.integers(0, 30))
def test_scholarship_violation_is_zero(g, c):
    assert calc.scholarship(g, c, True) == 0


# 6. Гаралтын олонлог + монотон: тэтгэлэг
@S
@given(g=st.floats(0, 4), c=st.integers(0, 30))
def test_scholarship_value_set(g, c):
    assert calc.scholarship(g, c, False) in {0, 50, 70, 100}


@S
@given(g1=st.floats(0, 4), g2=st.floats(0, 4), c=st.integers(0, 30))
def test_scholarship_monotonic_in_gpa(g1, g2, c):
    lo, hi = min(g1, g2), max(g1, g2)
    assert calc.scholarship(lo, c, False) <= calc.scholarship(hi, c, False)


# 7. Алдааны гэрээ: scholarship мужаас гадуур
@S
@given(g=st.one_of(st.floats(max_value=-0.001, allow_nan=False, allow_infinity=False),
                   st.floats(min_value=4.001, allow_nan=False, allow_infinity=False)),
       c=st.integers(0, 30))
def test_scholarship_bad_gpa_raises(g, c):
    with pytest.raises(ValueError):
        calc.scholarship(g, c, False)


# 8. Муж: хүчинтэй оролтод total_score ҮРГЭЛЖ 0..100
@S
@given(att=ATT, lab=LAB, q1=QUIZ, q2=QUIZ, exam=EXAM)
def test_total_score_in_0_100(att, lab, q1, q2, exam):
    assert 0 <= calc.total_score(att, lab, q1, q2, exam) <= 100


# 9. Алдааны гэрээ: total_score-ийн ТАЛБАР БҮР, ДООД БА ДЭЭД талаас
@pytest.mark.xfail(strict=True, reason="спек: лаб 0-40, гадуур бол ValueError; код lab=41-д ValueError өгөөгүй")
@S
@example(valid=(0, 0, 0, 0, 0), idx=1, above=True, delta=1)
@given(valid=st.tuples(ATT, LAB, QUIZ, QUIZ, EXAM),
       idx=st.integers(0, 4),
       above=st.booleans(),
       delta=st.integers(1, 1000))
def test_total_score_any_field_out_of_range_raises(valid, idx, above, delta):
    args = list(valid)
    lo, hi = LIMITS[idx]
    args[idx] = hi + delta if above else lo - delta
    with pytest.raises(ValueError):
        calc.total_score(*args)
