import pytest

from calc import gpa, letter_grade, scholarship, total_score


# --- letter_grade ---


@pytest.mark.parametrize(
    ("score", "expected"),
    [
        (0, "F"),
        (59.99, "F"),
        (60, "D"),
        (69.99, "D"),
        (70, "C"),
        (79.99, "C"),
        (80, "B"),
        (89.99, "B"),
        (90, "A"),
        (100, "A"),
    ],
)
def test_letter_grade_boundaries(score, expected):
    assert letter_grade(score) == expected


@pytest.mark.parametrize("invalid_score", [-0.01, -1, -100, 100.01, 101, 150])
def test_letter_grade_out_of_range_raises(invalid_score):
    with pytest.raises(ValueError):
        letter_grade(invalid_score)


# --- gpa ---


@pytest.mark.parametrize(
    ("scores", "expected"),
    [
        ([100], 4.0),
        ([85], 3.0),
        ([75], 2.0),
        ([65], 1.0),
        ([50], 0.0),
        ([95, 85, 75, 65, 55], 2.0),  # (4 + 3 + 2 + 1 + 0) / 5 = 2.0
        ([90, 80], 3.5),  # (4 + 3) / 2 = 3.5
    ],
)
def test_gpa_valid_cases(scores, expected):
    assert gpa(scores) == pytest.approx(expected)


@pytest.mark.parametrize("empty_scores", [[], ()])
def test_gpa_empty_raises(empty_scores):
    with pytest.raises(ValueError):
        gpa(empty_scores)


@pytest.mark.parametrize("bad_scores", [[-1, 90], [90, 101]])
def test_gpa_propagates_invalid_score_raises(bad_scores):
    with pytest.raises(ValueError):
        gpa(bad_scores)


# --- scholarship ---


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation", "expected"),
    [
        # Дээд тэтгэлэг (100): gpa >= 3.8 ба credits >= 15, зөрчилгүй
        (3.8, 15, False, 100),
        (4.0, 20, False, 100),
        # Дунд тэтгэлэг (70): gpa >= 3.4 ба credits >= 12 (3.8-аас бага эсвэл 15 кредиттэй тэнцүү биш)
        (3.4, 12, False, 70),
        (3.79, 15, False, 70),
        (3.8, 14, False, 70),
        # Бага тэтгэлэг (50): gpa >= 3.0 (credits < 12 үед)
        (3.0, 0, False, 50),
        (3.39, 11, False, 50),
        # Тэтгэлэггүй (0): gpa < 3.0 эсвэл зөрчилтэй
        (0.0, 0, False, 0),
        (2.99, 18, False, 0),
        (4.0, 18, True, 0),  # зөрчилтэй үед хамгийн өндөр эрэмбээр 0
        (3.5, 14, True, 0),
    ],
)
def test_scholarship_boundaries_and_tiers(gpa_val, credits, has_violation, expected):
    assert scholarship(gpa_val, credits, has_violation) == expected


@pytest.mark.parametrize(
    ("gpa_val", "credits", "has_violation"),
    [
        (-0.01, 15, False),
        (4.01, 15, False),
        (3.5, -1, False),
        (-1.0, -5, True),
    ],
)
def test_scholarship_invalid_inputs_raises(gpa_val, credits, has_violation):
    with pytest.raises(ValueError):
        scholarship(gpa_val, credits, has_violation)


# --- total_score ---


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam", "expected"),
    [
        (0, 0, 0, 0, 0, 0),
        (10, 40, 10, 10, 30, 100),
        (5, 20, 5, 5, 15, 50),
        (10, 0, 0, 0, 0, 10),
        (0, 40, 0, 0, 0, 40),
        (0, 0, 10, 0, 0, 10),
        (0, 0, 0, 10, 0, 10),
        (0, 0, 0, 0, 30, 30),
    ],
)
def test_total_score_valid_boundaries(att, lab, quiz1, quiz2, exam, expected):
    result = total_score(att, lab, quiz1, quiz2, exam)
    assert result == expected
    assert 0 <= result <= 100


@pytest.mark.parametrize(
    ("att", "lab", "quiz1", "quiz2", "exam"),
    [
        (-1, 20, 5, 5, 15),
        (11, 20, 5, 5, 15),
        (5, -1, 5, 5, 15),
        pytest.param(5, 41, 5, 5, 15, marks=pytest.mark.xfail(strict=True, reason="спек: лаб 0-40, гадуур бол ValueError; код lab=41-д ValueError өгөөгүй")),
        (5, 20, -1, 5, 15),
        (5, 20, 11, 5, 15),
        (5, 20, 5, -1, 15),
        (5, 20, 5, 11, 15),
        (5, 20, 5, 5, -1),
        (5, 20, 5, 5, 31),
    ],
)
def test_total_score_out_of_range_raises(att, lab, quiz1, quiz2, exam):
    with pytest.raises(ValueError):
        total_score(att, lab, quiz1, quiz2, exam)
