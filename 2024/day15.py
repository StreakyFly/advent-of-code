from utils import read_input

ROBOT_SYMBOL = "@"
EMPTY_SYMBOL = "."
WALL_SYMBOL = "#"
BOX_SYMBOL = "O"
BOX_SYMBOL_L = "["
BOX_SYMBOL_R = "]"


def parse_input(content: str) -> tuple[list[list[str]], str]:
    hmap, moves = content.split("\n\n")
    hmap = [list(row) for row in hmap.split()]
    moves = "".join(moves.split())
    return hmap, moves


def print_house_map(hmap: list[list[str]], add_space: bool = False) -> None:
    for row in hmap:
        print((" " if add_space else "").join(row))


def expand_map(hmap):
    new_hmap = [[] for _ in range(len(hmap))]
    for i, row in enumerate(hmap):
        for j, tile in enumerate(row):
            if tile == ROBOT_SYMBOL:
                new_hmap[i].extend([ROBOT_SYMBOL, EMPTY_SYMBOL])
            elif tile == BOX_SYMBOL:
                new_hmap[i].extend([BOX_SYMBOL_L, BOX_SYMBOL_R])
            else:
                new_hmap[i].extend([tile, tile])

    return new_hmap


def get_symbol_coords(hmap: list[list[str]], symbol: str) -> list[int]:
    coords = []
    for i, row in enumerate(hmap):
        for j, tile in enumerate(row):
            if tile == symbol:
                box_coordinate = 100 * i + j
                coords.append(box_coordinate)

    return coords


def find_robot_position(hmap: list[list[str]]) -> tuple[int, int]:
    for i, row in enumerate(hmap):
        if ROBOT_SYMBOL in row:
            return i, row.index(ROBOT_SYMBOL)


def can_push(row: list[str]) -> bool:
    for tile in row:
        if tile == WALL_SYMBOL:
            return False
        if tile == EMPTY_SYMBOL:
            return True
    return False


def push(row: list[str]):
    first_empty_tile = row.index(EMPTY_SYMBOL)
    row[1:first_empty_tile+1] = row[0:first_empty_tile]
    row[0] = EMPTY_SYMBOL
    return row


def attempt_push(hmap: list[list[str]], curr_pos: tuple[int, int], direction: str) -> tuple[int, int]:
    i, j = curr_pos
    if direction == ">":
        row = hmap[i][j:]
        if can_push(row):
            row = push(row)
            hmap[i][j:] = row
            j += 1
    elif direction == "v":
        row = [row[j] for row in hmap[i:]]
        if can_push(row):
            row = push(row)
            for ind in range(i, i+len(row)):
                hmap[ind][j] = row[ind - i]
            i += 1
    elif direction == "<":
        row = hmap[i][:j + 1][::-1]
        if can_push(row):
            row = push(row)[::-1]
            hmap[i][:j + 1] = row
            j -= 1
    elif direction == "^":
        row = [row[j] for row in hmap[:i + 1]][::-1]
        if can_push(row):
            row = push(row)[::-1]
            for ind in range(i-len(row)+1, i+1):
                hmap[ind][j] = row[ind]
            i -= 1

    return i, j


def part1(content: str) -> int:
    hmap, moves = parse_input(content)
    curr_pos = find_robot_position(hmap)

    for direction in moves:
        curr_pos = attempt_push(hmap, curr_pos, direction)

    return sum(get_symbol_coords(hmap, BOX_SYMBOL))


def part2(content: str) -> int:
    # NOT finished - functions like attempt_push(), can_push() and push() should be adjusted,
    #  to be able to handle wide boxes (that are made out of two elements).
    hmap, moves = parse_input(content)
    hmap = expand_map(hmap)
    curr_pos = find_robot_position(hmap)

    print_house_map(hmap)
    for direction in moves:
        curr_pos = attempt_push(hmap, curr_pos, direction)

    return sum(get_symbol_coords(hmap, BOX_SYMBOL_L))


print(f"Part 1: {part1(read_input(__file__))}")  # 1456590
print(f"Part 2: {part2(read_input(__file__))}")  # TBD
