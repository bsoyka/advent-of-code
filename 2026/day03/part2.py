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


def square_from(a: Point, b: Point) -> Square:
    down = b[0] - a[0]
    over = b[1] - a[1]

    # figured out by looking at example diagram
    c_y = b[0] + over
    c_x = b[1] - down
    d_y = c_y - down
    d_x = c_x - over

    return frozenset((a, b, (c_y, c_x), (d_y, d_x)))


for a in trees:
    for b in trees:
        if a == b:
            continue

        if (square := square_from(a, b)) <= trees:
            squares.add(square)

logger.success("Result: {}", len(squares))
