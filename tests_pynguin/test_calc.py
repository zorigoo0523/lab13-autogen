#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    var_34 = calc_.gpa(scores=b"?*")
    assert var_34 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_39 = calc_.total_score(
        att=var_19, lab=var_19, quiz1=var_19, quiz2=var_34, exam=var_19
    )
    assert var_39 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.gpa(scores={})


def test_1():
    var_34 = calc_.gpa(scores=b"?*")
    assert var_34 == pytest.approx(0.5, abs=0.01, rel=0.01)


def test_2():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-1920.02,
            lab={"F": False},
            quiz1={},
            quiz2=-1496.95,
            exam=(-307, True, 1),
        )


def test_3():
    var_11 = calc_.letter_grade(score=True)
    assert var_11 == "F"


def test_4():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0


def test_5():
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=-307, credits=lambda *args, **kwargs: True, has_violation={}
        )


def test_6():
    var_15 = b"\x8d\xe3D\xc6C\x0e\x93\x85%I\xba\xec"
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=137, credits=var_15, has_violation=var_15)


def test_7():
    with pytest.raises(ValueError):
        calc_.gpa(scores=(False, -1735.42))


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b">\x9bN")


def test_9():
    var_40 = calc_.gpa(scores=b"?*")
    assert var_40 == pytest.approx(0.5, abs=0.01, rel=0.01)
    var_41 = calc_.total_score(
        att=var_40, lab=var_40, quiz1=var_40, quiz2=var_40, exam=var_40
    )
    assert var_41 == pytest.approx(2.5, abs=0.01, rel=0.01)


def test_10():
    var_19 = calc_.letter_grade(score=90)
    assert var_19 == "A"


def test_11():
    with pytest.raises(ValueError):
        calc_.total_score(
            att=2568, lab=False, quiz1="C", quiz2=False, exam=(False, True)
        )


def test_12():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    var_25 = calc_.letter_grade(score=var_19)
    assert var_25 == "F"
    var_30 = lambda *args, **kwargs: -2520
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=209, quiz1=var_25, quiz2=var_25, exam=var_30)


def test_13():
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=3.0, credits=-2351.51, has_violation=3223)


def test_14():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"V\x9c\x88\x82\xeeC2")


def test_15():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    var_46 = calc_.scholarship(
        gpa_val=var_19,
        credits=var_19,
        has_violation=b"-\xa31\xa0\x00{\x914`\x82\xc0R\x04",
    )
    assert var_46 == 0


def test_16():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19,
            lab=var_19,
            quiz1=4140.98,
            quiz2=var_19,
            exam=b"#\xa3\x9b\xdc\xfc\xc7\x89f\xfaY\x8e\xd0\x8b\x17N",
        )


def test_17():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    var_50 = str
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19, lab=var_19, quiz1=-784.05, quiz2=var_50, exam=-3073
        )


def test_18():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    var_34 = calc_.gpa(scores=b"?*")
    assert var_34 == pytest.approx(0.5, abs=0.01, rel=0.01)
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19, lab=var_34, quiz1=var_34, quiz2=var_19, exam=4468.19
        )


def test_19():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"A?Mm(\x1b^\xe3\xe0$\xd7\x97")


def test_20():
    var_19 = -580.24
    with pytest.raises(ValueError):
        calc_.total_score(att=False, lab=var_19, quiz1=False, quiz2=var_19, exam=None)


def test_21():
    var_40 = True
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_40, lab=var_40, quiz1=var_40, quiz2=-3309, exam=object
        )


def test_22():
    var_40 = True
    var_51 = calc_.total_score(
        att=var_40, lab=var_40, quiz1=var_40, quiz2=var_40, exam=var_40
    )
    assert var_51 == 5
    var_54 = calc_.total_score(
        att=var_40, lab=var_40, quiz1=var_40, quiz2=var_40, exam=var_40
    )
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_54, lab=var_51, quiz1=var_54, quiz2=695.12, exam=False
        )


def test_23():
    var_19 = calc_.scholarship(gpa_val=2, credits=2379, has_violation=False)
    assert var_19 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_19, lab=var_19, quiz1=var_19, quiz2=var_19, exam=-3607.77
        )
