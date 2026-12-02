from itertools import cycle
from pathlib import Path

from loguru import logger

with (Path(__file__).parent / "input.txt").open() as f:
    MOVES = list(f.read())
logger.debug("Loaded move data")

# itertools provides an infinitely looping cycle() function
sequence = cycle("roygbv")

traveled = 0
current_letter = next(sequence)  # Start at r

for letter_to_find in MOVES:
    # Always move at least once
    current_letter = next(sequence)
    traveled += 1

    # Then keep moving until we find the right letter
    # Won't execute this block if the first step already got us there
    while current_letter != letter_to_find:
        current_letter = next(sequence)
        traveled += 1

logger.success("Result: {}", traveled)
