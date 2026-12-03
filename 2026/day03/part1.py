from itertools import combinations
from pathlib import Path

from loguru import logger

type Point = tuple[int, int]
type Square = frozenset[Point]  # frozenset makes order not matter

with (Path(__file__).parent / "input.txt").open() as f:
    ROWS = f.read().splitlines()
logger.debug("Loaded map data")

trees: set[Point] = set()
squares: set[Square] = set()

# Start by finding all tree locations
for y, row in enumerate(ROWS):
    for x, cell in enumerate(row):
        if cell == "#":
            trees.add((y, x))

for i in range(len(ROWS)):
    # For each row, check each pair of trees, as they could each act as
    # the top corners of a square
    tree_pairs_on_row = combinations(((y, x) for (y, x) in trees if y == i), 2)

    for (top_y, left_x), (_, right_x) in tree_pairs_on_row:
        # Move down by the "side length" (distance between the trees)
        # to get coordinates for the bottom corners to check if there
        # are trees there too
        bottom_y = top_y + abs(right_x - left_x)

        if (bottom_y, left_x) in trees and (bottom_y, right_x) in trees:
            # We have a square!
            squares.add(
                frozenset(
                    (
                        (top_y, left_x),
                        (top_y, right_x),
                        (bottom_y, left_x),
                        (bottom_y, right_x),
                    )
                )
            )

logger.success("Result: {}", len(squares))
