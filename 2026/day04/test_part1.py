from pytest import mark

from .part1 import calculate_result, min_instructions

PART_1_CASES = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
]


@mark.parametrize(("barcode", "expected_min"), PART_1_CASES)
def test_min_instructions(barcode: str, expected_min: int):
    assert min_instructions(barcode) == expected_min


def test_calculate_result():
    assert calculate_result([case[0] for case in PART_1_CASES]) == 16
