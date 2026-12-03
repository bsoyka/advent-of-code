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

# every square will have a "starting tree" (a) where there's at least one tree below and/or right of it, so greater x and/or y
#
# for each tree, pair with all other trees below and/or right (b), then get coord difference between the pair
#
# rotate accordingly (c,d) and if the last two points exist using those same vals we have a SQUARE!!

for a_y, a_x in trees:
    for b_y,b_x in trees:
        if a_y==b_y and a_x==b_x:
            # a and b are same tree, skip
            continue
        elif b_y>a_y or b_x>a_x:
            down = b_y-a_y
            over = b_x-a_x

            # figured out by looking at example diagram
            c_y = b_y+over
            c_x = b_x-down
            d_y = c_y-down
            d_x = c_x-over

            if (c_y, c_x) in trees and (d_y, d_x) in trees:
                # still not sure if sort needed
                squares.add(
                    tuple(
                        sorted(
                            (
                                (a_y, a_x),
                                (b_y, b_x),
                                (c_y, c_x),
                                (d_y, d_x),
                            )
                        )
                    )
                )

logger.success("Result: {}", len(squares))
