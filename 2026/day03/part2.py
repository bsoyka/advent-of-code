from itertools import permutations
from pathlib import Path

from loguru import logger

type Point = tuple[int, int]
type Square = frozenset[Point]  # frozenset makes order not matter

with (Path(__file__).parent / "input.txt").open() as f:
    ROWS = f.read().splitlines()
logger.debug("Loaded map data")

trees: set[Point] = {
    (y, x) for y, row in enumerate(ROWS) for x, cell in enumerate(row) if cell == "#"
}


def square_from(a: Point, b: Point) -> Square:
    """Calculate the points of a possible tree square in part 2.

    Interestingly, this function would also work as the square_from()
    for part 1; it's just more versatile to support part 2.

    Args:
        a, b: The two points representing the first two corners of the
            potential square.

    Returns:
        A Square (frozenset) of four points to check for trees.
    """

    # Unlike part 1, where the square had to sit nicely on the grid,
    # part 2 requires us to consider squares that have been "rotated".
    # We can find the vector between the first two points, then
    # continue rotating that vector clockwise to find the remaining two
    # corners of the possible square.

    down = b[0] - a[0]
    over = b[1] - a[1]

    c_y = b[0] + over
    c_x = b[1] - down
    d_y = c_y - down
    d_x = c_x - over

    return frozenset(
        (
            a,
            b,
            (c_y, c_x),
            (d_y, d_x),
        )
    )


squares: set[Square] = {
    square
    # Switch from combinations to permutations because order matters in part 2
    for a, b in permutations(trees, 2)
    if (square := square_from(a, b)) <= trees
}

logger.success("Result: {}", len(squares))
