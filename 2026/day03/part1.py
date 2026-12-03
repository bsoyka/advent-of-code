from itertools import combinations
from math import comb
from pathlib import Path

from loguru import logger

with (Path(__file__).parent / "input.txt").open() as f:
    ROWS = [r.strip() for r in f.readlines()]
logger.debug("Loaded data")

trees: set[tuple[int, int]] = set()

for y, row in enumerate(ROWS):
    for x, cell in enumerate(row):
        if cell == "#":
            trees.add((y, x))

# now have list of tree locations

squares: set[
    tuple[tuple[int, int], tuple[int, int], tuple[int, int], tuple[int, int]]
] = set()

for i in range(len(ROWS)):
    tree_pairs_on_row = combinations(((y, x) for (y, x) in trees if y == i), 2)
    for (top_y, left_x), (_, right_x) in tree_pairs_on_row:
        # side length inclusive of one point
        # not sure if abs needed
        side = abs(right_x - left_x)

        bottom_y = top_y + side

        if (bottom_y, left_x) in trees and (bottom_y, right_x) in trees:
            # not sure if sort needed
            squares.add(
                tuple(
                    sorted(
                        (
                            (top_y, left_x),
                            (top_y, right_x),
                            (bottom_y, left_x),
                            (bottom_y, right_x),
                        )
                    )
                )
            )

logger.success("Result: {}", len(squares))
