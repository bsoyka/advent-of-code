from collections import Counter
from math import prod
from pathlib import Path
from typing import Iterable

from loguru import logger


def find_least_common(ids: list[str]) -> Iterable[int]:
    counter = Counter(ids)

    # (id, frequency) pairs like [("123", 7), ("456", 6), ("789", 6)]
    # No built-in .least_common(), so get all frequencies and find the last 3 manually
    frequency_pairs = counter.most_common()[-3:]

    return (int(id) for id, _ in frequency_pairs)


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded instruction data")

    least_common = find_least_common(INPUT_TEXT)
    logger.debug("Found least common items")

    logger.success("Result: {}", prod(least_common))
