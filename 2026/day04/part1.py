from pathlib import Path

from loguru import logger


def min_instructions(barcode: str) -> int:
    """Find the fewest number of instructions required to reprint a
    given barcode.

    Rather than directly testing every possible set of instructions
    until finding a good one (as was my initial solution to part 1), we
    instead look at what a pattern of a given length would mean for the
    barcode as a whole.

    Let's say we're looking at the pattern 'rgb???rgb?' and want to
    know if k=3 instructions would be enough to reprint the barcode
    (spoiler alert, it is). Since those 3 instructions would repeat,
    without even knowing what they are, we know every 3rd letter should
    be the same when starting at any point in the string. We can group
    the letters to check this with some string slicing magic. Starting
    at r=0,1,2, we'll use k=3 to make the groups 'r?r?', 'g?g', and
    'b?b'. In each of those groups, if there's no more than one legible
    color (not a ?), we're good. If all the groups for a given k look
    good, we've found an answer and don't need to check higher ks.

    Args:
        barcode: A barcode pattern, possibly including illegible
            colors.

    Returns:
        The length of a minimal set of instructions to reprint the
        barcode.
    """

    # Start by looping through all possible lengths of instructions we
    # could end up with, from 1 to the length of the pattern itself
    for k in range(1, len(barcode) + 1):
        # See the docstring for more details
        if all(len(set(barcode[r::k]) - {"?"}) <= 1 for r in range(k)):
            return k

    # The loop should always return something, so this final return
    # should never be reached, but we put a value here just to make the
    # type checker shut up
    return len(barcode)


def calculate_result(barcodes: list[str]) -> int:
    """Calculate the total number of required instructions to reprint a
    list of barcodes.

    Args:
        barcodes: A list of barcode patterns.

    Returns:
        The sum of the fewest number of instructions required to
        reprint each barcode.
    """
    return sum(min_instructions(barcode) for barcode in barcodes)


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded barcode data")

    logger.success("Result: {}", calculate_result(INPUT_TEXT))
