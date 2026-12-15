#  This file was automatically generated using Pynguin.

import pytest
import sys
import calc

calc_ = sys.modules["calc"]


def test_0():
    with pytest.raises(ValueError):
        calc_.gpa(scores=None)


def test_1():
    var_4 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_4 == 50


def test_2():
    var_2 = calc_.letter_grade(score=3)
    assert var_2 == "F"


def test_3():
    with pytest.raises(ValueError):
        calc_.letter_grade(score=-119.67)


def test_4():
    var_4 = calc_.gpa(scores=[2])
    assert var_4 == pytest.approx(0.0, abs=0.01, rel=0.01)


def test_5():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_4, lab=var_4, quiz1=var_4, quiz2=var_4, exam=-4947)


def test_6():
    var_2 = calc_.letter_grade(score=3)
    assert var_2 == "F"
    var_17 = abs
    with pytest.raises(ValueError):
        calc_.total_score(
            att=1099.99, lab=var_2, quiz1=var_17, quiz2=var_2, exam=var_17
        )


def test_7():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    with pytest.raises(ValueError):
        calc_.total_score(
            att=-596.12,
            lab=[190],
            quiz1=-2510,
            quiz2=var_4,
            exam=complex(-3269.748, 1406.14878),
        )


def test_8():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"z\xab\xcapt")


def test_9():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_15 = calc_.scholarship(gpa_val=True, credits=var_4, has_violation={})
    var_30 = calc_.letter_grade(score=var_4)
    assert var_30 == "F"
    var_29 = calc_.total_score(
        att=var_4, lab=var_15, quiz1=var_4, quiz2=var_15, exam=var_15
    )
    assert var_29 == 0
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=-1433, credits=var_30, has_violation=var_30)


def test_10():
    var_4 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(att=2, lab=337.34, quiz1=var_4, quiz2=var_4, exam=var_4)


def test_11():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0


def test_12():
    var_22 = calc_.letter_grade(score=12)
    assert var_22 == "F"
    with pytest.raises(ValueError):
        calc_.scholarship(
            gpa_val=847.33,
            credits=lambda *args, **kwargs: [-1494.45, "]"],
            has_violation=2517,
        )


def test_13():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_22 = lambda *args, **kwargs: False
    with pytest.raises(ValueError):
        calc_.scholarship(gpa_val=False, credits=-427, has_violation=var_22)


def test_14():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_15 = calc_.scholarship(gpa_val=var_4, credits=var_4, has_violation=var_4)
    assert var_15 == 0


def test_15():
    var_11 = calc_.gpa(scores=b"^T")
    assert var_11 == pytest.approx(3.5, abs=0.01, rel=0.01)
    var_17 = calc_.letter_grade(score=var_11)
    assert var_17 == "F"


def test_16():
    var_21 = calc_.letter_grade(score=70)
    assert var_21 == "C"


def test_17():
    var_4 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_4 == 50
    var_33 = calc_.scholarship
    with pytest.raises(ValueError):
        calc_.total_score(
            att=True,
            lab=-746.09,
            quiz1=var_33,
            quiz2=b"\xc5\x0f\xb1\xec\x85\xbd.\xc3\xc5\x04\xb8\xfb!",
            exam={
                '\nЛаб 13-ын бай модуль — тэтгэлэг, дүнгийн тооцоолол (Лаб 9/11-ийн Java хувилбарын Python порт).\n\nСПЕЦИФИКАЦИ (oracle):\n  letter_grade(score): 90-100 -> "A", 80-89.99 -> "B", 70-79.99 -> "C",\n                       60-69.99 -> "D", 0-59.99 -> "F"; гадуур бол ValueError.\n  gpa(scores):         дүнгүүдийн голч (A=4, B=3, C=2, D=1, F=0);\n                       хоосон жагсаалтад ValueError.\n  scholarship(gpa_val, credits, has_violation):\n                       зөрчилтэй бол 0; gpa>=3.8 ба credits>=15 бол 100;\n                       gpa>=3.4 ба credits>=12 бол 70; gpa>=3.0 бол 50; бусад 0.\n                       gpa 0-4, credits 0+ гадуур бол ValueError.\n  total_score(att, lab, quiz1, quiz2, exam):\n                       Хичээлийн онооны задаргаа: ирц 0-10, лаб 0-40,\n                       сорил тус бүр 0-10, шалгалт 0-30; гадуур бол ValueError.\n                       Буцаах утга ҮРГЭЛЖ 0-100 хооронд байна.\n\nАНХААР: Модульд ЗОРИУДААР суулгасан алдаа бий — аль автомат арга олохыг ажиглана.\n': var_4,
                "Шалгалт 0-30 хооронд": var_4,
                "F": True,
            },
        )


def test_18():
    var_4 = calc_.scholarship(gpa_val=3.8, credits=True, has_violation=False)
    assert var_4 == 50
    with pytest.raises(ValueError):
        calc_.total_score(att=True, lab=1, quiz1=var_4, quiz2=var_4, exam=var_4)


def test_19():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_15 = -18.953691043373112
    var_18 = dict
    with pytest.raises(ValueError):
        calc_.total_score(
            att=var_4,
            lab=var_4,
            quiz1=var_15,
            quiz2=complex(-3438.7, -1654.0),
            exam=var_18,
        )


def test_20():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_15 = calc_.scholarship(gpa_val=True, credits=var_4, has_violation={})
    var_29 = calc_.total_score(
        att=var_4, lab=var_15, quiz1=var_4, quiz2=var_15, exam=var_15
    )
    assert var_29 == 0


def test_21():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    var_15 = calc_.scholarship(gpa_val=var_4, credits=var_4, has_violation=var_4)
    assert var_15 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_15, lab=var_4, quiz1=var_4, quiz2=var_4, exam=866.2)


def test_22():
    with pytest.raises(ValueError):
        calc_.gpa(scores=b"A\xe3;\xdd\x1b")


def test_23():
    var_4 = calc_.scholarship(
        gpa_val=True,
        credits=False,
        has_violation=b"$\xad\x8b\x1c?\x0e\xd8\xa8\xda\xecv",
    )
    assert var_4 == 0
    with pytest.raises(ValueError):
        calc_.total_score(att=var_4, lab=var_4, quiz1=var_4, quiz2=-1211, exam=var_4)
