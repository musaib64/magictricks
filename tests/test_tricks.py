
from math_magic_tricks import birth_year_trick


def test_original_example():
    assert birth_year_trick(14, 1998) == 1428


def test_different_number():
    assert birth_year_trick(37, 1998) == 3728


def test_different_target_year():
    assert birth_year_trick(14, 1998, target_year=2030) == 1432


def test_negative_number():
    assert birth_year_trick(-2, 1998) == -172


def test_rejects_float():
    try:
        birth_year_trick(14.5, 1998)
    except TypeError:
        pass
    else:
        raise AssertionError("Expected TypeError")
