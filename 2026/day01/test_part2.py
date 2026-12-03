from math import prod

from .part2 import find_least_common


def test_example():
    ids = [
        "57",
        "57",
        "55",
        "57",
        "76",
        "78",
        "57",
        "45",
        "43",
        "78",
        "43",
        "76",
        "43",
        "78",
        "57",
        "45",
        "57",
        "76",
        "43",
        "43",
        "76",
    ]

    most_common = sorted(list(find_least_common(ids)))
    assert most_common == [45, 55, 78]
    assert prod(most_common) == 193050
