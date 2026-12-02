from collections import Counter
from math import prod, lcm, gcd
from functools import reduce, cache
from itertools import cycle
from pathlib import Path

from loguru import logger

with (Path(__file__).parent / "input.txt").open() as f:
    INPUT_TEXT = f.read()
logger.debug("Loaded instruction data")

sequence = cycle("roygbv")
MOVES = list(INPUT_TEXT)
result = 0

current_letter = next(sequence)
for next_letter in MOVES:
    logger.debug("{} need to go to {}",current_letter,next_letter)
    current_letter = next(sequence)
    result+=1
    while current_letter != next_letter:
        current_letter = next(sequence)
        result+=1
    logger.debug("Now {}",result)

logger.success("Result: {}", result)
