from collections import Counter
from functools import cache
from itertools import combinations, cycle, permutations, product
from math import ceil, prod
from pathlib import Path
from typing import Iterable

from loguru import logger


def min_instructions(pattern: str) -> int:
    for k in range(1, len(pattern) + 1):
        if all(len(set(pattern[r::k]) - {"?"}) <= 1 for r in range(k)):
            return k


def calculate_result(input_lines: list[str]):
    return min_instructions("".join(input_lines))


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded data")

    result = calculate_result(INPUT_TEXT)

    logger.success("Result: {}", result)
