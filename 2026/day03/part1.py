from itertools import combinations
from pathlib import Path

from loguru import logger

type Point = tuple[int, int]
type Square = frozenset[Point]  # frozenset makes order not matter

with (Path(__file__).parent / "input.txt").open() as f:
    ROWS = f.read().splitlines()
logger.debug("Loaded map data")

# Start by getting the locations of all trees. I use a coordinate
# system where y is the row, x is the column, and the very first
# character in the file is (0,0).
trees: set[Point] = {
    (y, x) for y, row in enumerate(ROWS) for x, cell in enumerate(row) if cell == "#"
}


def square_from(a: Point, b: Point) -> Square:
    """Calculate the points of a possible tree square.

    Args:
        a, b: The two points representing the corners on the top side
            of the potential square.

    Returns:
        A Square (frozenset) of four points to check for trees.
    """

    bottom_y = a[0] + abs(b[1] - a[1])

    return frozenset((a, b, (bottom_y, a[1]), (bottom_y, b[1])))


squares: set[Square] = {
    square
    #
    # itertools.combinations() allows us to check all pairs of trees
    # (without considering order, like permutations would). We iterate
    # over all pairs and use each pair that shares a row, treating it
    # as the possible top side of a square.
    for a, b in combinations(trees, 2)
    if a[0] == b[0]
    #
    # Two interesting operators being used here:
    # - The walrus operator (:=) assigns `square` a value and returns
    #   that value at the same time so we can use it right away in the
    #   comparison.
    # - The <= operator here checks if `square` is a subset of `trees`,
    #   making it so we don't need to check each point individually for
    #   a tree.
    and (square := square_from(a, b)) <= trees
}

logger.success("Result: {}", len(squares))
