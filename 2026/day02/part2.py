from functools import cache
from pathlib import Path

from loguru import logger

ORDER = "roygbv"
N = len(ORDER)

with (Path(__file__).parent / "input.txt").open() as f:
    input_text = list(f.read())
logger.debug("Loaded instruction data")


@cache
def furthest_moves_and_distances(current_letter: str) -> tuple[tuple[int, str], ...]:
    """For a given position, calculate the best moves to search for.

    For example, a robot at a red waypoint should first try to go to
    the next red waypoint, then if that's not a possible move, try
    'vbgyo' in that order.

    Args:
        current_letter: The current position of the robot.

    Returns:
        Pairings of distances and letters representing possible moves,
        with the best moves first. For example:

        ((6, 'r'), (5, 'v'), (4, 'b'), (3, 'g'), (2, 'y'), (1, 'o'))
    """

    # This function is just two lines of code. Yes, I could save 0.6 ms
    # (I checked) by dropping this logic directly into the main loop,
    # but it wouldn't be quite as clean and I wouldn't be able to write
    # such a beautiful docstring for your enjoyment.

    i = ORDER.index(current_letter)

    # For each distance (d=6,5,4,3,2,1), get the letter that far away
    # Not using the same cycle() strategy because we don't need current letter
    return tuple((d, ORDER[(i + d) % N]) for d in range(N, 0, -1))


result = 0
current_letter = "r"

# Removing moves as they're used, so loop until nothing's left
while input_text:
    # Check all letters to see if they're possible, starting with highest value
    for distance, potential_move in furthest_moves_and_distances(current_letter):
        if potential_move in input_text:
            # We found the best move

            # Drop one instance (the first) so it can't be reused
            input_text.remove(potential_move)

            result += distance
            current_letter = potential_move

            break

logger.success("Result: {}", result)
