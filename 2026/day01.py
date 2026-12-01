from collections import Counter
from heapq import nlargest, nsmallest
from math import prod

from utils import read_input


def parse_input(content: str) -> list[int]:
    return list(map(int, content.splitlines()))


def count_numbers(content: str) -> Counter[int]:
    numbers = parse_input(content)
    return Counter(numbers)


def part1(content: str) -> int:
    counts = count_numbers(content)
    top3 = nlargest(3, counts, key=counts.get)
    return prod(top3)


def part2(content: str) -> int:
    counts = count_numbers(content)
    bottom3 = nsmallest(3, counts, key=counts.get)
    return prod(bottom3)


print(f"Part 1: {part1(read_input(__file__))}")  # 71020800
print(f"Part 2: {part2(read_input(__file__))}")  # 31507434
