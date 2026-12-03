from collections import Counter
from math import prod
from pathlib import Path
from typing import Iterable

from loguru import logger


def find_most_common(ids: list[str]) -> Iterable[int]:
    counter = Counter(ids)

    # (id, frequency) pairs like [("123", 7), ("456", 6), ("789", 6)]
    frequency_pairs = counter.most_common(3)

    return (int(id) for id, _ in frequency_pairs)


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded instruction data")

    most_common = find_most_common(INPUT_TEXT)
    logger.debug("Found most common items")

    logger.success("Result: {}", prod(most_common))
