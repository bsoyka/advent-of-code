from pathlib import Path
from math import prod
from loguru import logger

with (Path(__file__).parent / "input.txt").open() as f:
    INPUT_TEXT = f.readlines()
logger.debug("Loaded instruction data")

counts = {}

for item in INPUT_TEXT:
    item=item.strip()
    if item in counts:
        counts[item]+= 1
    else:
        counts[item]=1

top3 = sorted(list(counts.keys()), key=counts.get)[::-1][:3]

logger.success("Result: {}", prod(map(int,top3)))
