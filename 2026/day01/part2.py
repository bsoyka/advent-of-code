from collections import Counter
from math import prod
from pathlib import Path

from loguru import logger

with (Path(__file__).parent / "input.txt").open() as f:
    INPUT_TEXT = f.readlines()
logger.debug("Loaded instruction data")

counter = Counter(int(line) for line in INPUT_TEXT)

# Returns (id, frequency) pairs like [(123, 7), (456, 6), (789, 6)]
# No built-in .least_common(), so get all frequencies and find the last 3 manually
top3 = counter.most_common()[-3:]

logger.success("Result: {}", prod(int(item[0]) for item in top3))
