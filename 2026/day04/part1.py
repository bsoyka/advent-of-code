from collections import Counter
from functools import cache
from itertools import combinations, cycle, permutations, product
from math import ceil, prod
from pathlib import Path
from typing import Iterable

from loguru import logger


def matches_pattern(test_instruction: str, instruction_pattern: str) -> bool:
    if len(test_instruction) != len(instruction_pattern):
        return False

    for test_char, pattern_char in zip(test_instruction, instruction_pattern):
        if pattern_char == "?":
            continue
        if test_char != pattern_char:
            return False

    return True


def fills_pattern(test_instruction: str, instruction_pattern: str) -> bool:
    needed_len = len(instruction_pattern)
    repeat_times = ceil(needed_len / len(test_instruction))
    filled = (test_instruction * repeat_times)[:needed_len]
    return matches_pattern(filled, instruction_pattern)


def fills_pattern_considering_illegible(
    test_instruction: str, instruction_pattern: str
) -> bool:
    char_tuples = (color if color != "?" else tuple("roygbv") for color in test_instruction)

    for char_tuple in product(*char_tuples):
        # logger.info(char_tuple)
        if fills_pattern("".join(char_tuple), instruction_pattern):
            return True
    return False


def min_instructions(instruction_pattern: str) -> int:
    possible_instruction = ""
    for character in instruction_pattern:
        possible_instruction += character
        # logger.debug("For {} trying {}",instruction_pattern,possible_instruction)

        if fills_pattern_considering_illegible(
            possible_instruction, instruction_pattern
        ):
            # logger.info("Worked")
            return len(possible_instruction)

    return -1


def calculate_result(input_lines: list[str]):
    return sum(min_instructions(line) for line in input_lines)


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded data")

    result = calculate_result(INPUT_TEXT)

    logger.success("Result: {}", result)
