from collections import Counter
from collections.abc import Iterator

from utils import read_input


WAYPOINTS_MAP = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}


def parse_input(content: str) -> Iterator[int]:
    return (WAYPOINTS_MAP[x] for x in content)


def part1(content: str) -> int:
    path = parse_input(content)
    n = len(WAYPOINTS_MAP)

    dist = 0
    prev = 0
    for curr in path:
        dist += (curr - prev) % n or n
        prev = curr

    return dist


def part2(content: str) -> int:
    path = parse_input(content)
    n = len(WAYPOINTS_MAP)
    counter = Counter(path)
    order = (0, 5, 4, 3, 2, 1)

    dist = 0
    prev = 0
    for curr in order:
        count = counter[curr]
        if count == 0:
            continue

        dist += (curr - prev) % n or n
        dist += (count - 1) * n
        prev = curr

    return dist


content = read_input(__file__)
print(f"Part 1: {part1(content)}")  # 3963
print(f"Part 2: {part2(content)}")  # 6427
