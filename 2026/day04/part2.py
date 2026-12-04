from pathlib import Path

from loguru import logger

try:
    from .part1 import min_instructions
except ImportError:
    from part1 import min_instructions


def calculate_result(barcode_parts: list[str]):
    """Calculate the total number of required instructions to reprint a
    giant barcode.

    This reuses the min_instructions() function from part 1, as it was
    rewritten to align with the inherent time complexity requirement of
    part 2.

    Args:
        barcodes: A list of parts of the barcode, split by those pesky
            newlines.

    Returns:
        The sum of the fewest number of instructions required to
        reprint the barcode after combining its annoyingly split parts.
    """
    return min_instructions("".join(barcode_parts))


if __name__ == "__main__":
    with (Path(__file__).parent / "input.txt").open() as f:
        INPUT_TEXT = f.read().splitlines()
    logger.debug("Loaded barcode data")

    logger.success("Result: {}", calculate_result(INPUT_TEXT))
