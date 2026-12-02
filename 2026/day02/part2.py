from collections import Counter
from math import prod, lcm, gcd
from functools import reduce, cache
from itertools import cycle
from pathlib import Path

from loguru import logger

ORDER="roygbv"

with (Path(__file__).parent / "input.txt").open() as f:
    input_text = list(f.read())
logger.debug("Loaded instruction data")

@cache
def furthest_moves_from_letter(letter: str) -> str:
    i = ORDER.index(letter)
    return (ORDER[i+1:]+ORDER[:i+1])


result = 0
current_letter="b"

while input_text:
    # logger.debug("at {}",current_letter)
    furthest_moves_and_distances = list(enumerate(furthest_moves_from_letter(current_letter),start=1))[::-1]
    # print(furthest_moves_and_distances)
    # find the best available move, plus its distance (index+1)
    for distance,potential_move in furthest_moves_and_distances:
        logger.debug("considering {} for {}",potential_move,distance)

        if potential_move in input_text:
            input_text.pop(input_text.index(potential_move))
            result+=distance
            current_letter=potential_move
            break

    # input() # pause

    # remove it from the moves list
    # add the distance to the result


# sequence=cycle(ORDER)
# MOVES = list(INPUT_TEXT)
# result = 0
#
# current_letter = next(sequence)
# for next_letter in MOVES:
#     # logger.debug("{} need to go to {}",current_letter,next_letter)
#     current_letter = next(sequence)
#     result+=1
#     while current_letter != next_letter:
#         current_letter = next(sequence)
#         result+=1
#     # logger.debug("Now {}",result)

logger.success("Result: {}", result)
