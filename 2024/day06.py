from utils import read_input


ROTATE_CYCLE = ["^", ">", "v", "<"]
OBSTRUCTION_SYMBOL = "#"
VISITED_SYMBOL = "X"


def parse_input(content: str) -> list[list[str]]:
    return [list(row) for row in content.splitlines()]


def rotate_guard(current_rotation):
    return ROTATE_CYCLE[(ROTATE_CYCLE.index(current_rotation) + 1) % 4]


def get_guard_info(area):
    for i, row in enumerate(area):
        for j, tile in enumerate(row):
            if tile in ROTATE_CYCLE:
                return (i, j), tile


def print_area(area):
    print("\n".join(" ".join(row) for row in area))


def move_guard(area, direction, row, col, width, height):
    guard_in_area = True
    if direction == "^":
        if row == 0:
            guard_in_area = False
        elif row > 0 and area[row - 1][col] != OBSTRUCTION_SYMBOL:
            area[row - 1][col] = VISITED_SYMBOL
            row -= 1
        else:
            direction = rotate_guard(direction)
    elif direction == "v":
        if row == height - 1:
            guard_in_area = False
        elif row + 1 < height and area[row + 1][col] != OBSTRUCTION_SYMBOL:
            area[row + 1][col] = VISITED_SYMBOL
            row += 1
        else:
            direction = rotate_guard(direction)
    elif direction == ">":
        if col == width - 1:
            guard_in_area = False
        elif col + 1 < width and area[row][col + 1] != OBSTRUCTION_SYMBOL:
            area[row][col + 1] = VISITED_SYMBOL
            col += 1
        else:
            direction = rotate_guard(direction)
    elif direction == "<":
        if col == 0:
            guard_in_area = False
        elif col > 0 and area[row][col - 1] != OBSTRUCTION_SYMBOL:
            area[row][col - 1] = VISITED_SYMBOL
            col -= 1
        else:
            direction = rotate_guard(direction)

    return guard_in_area, direction, (row, col)


def part1(content: str) -> int:
    area = parse_input(content)

    (row, col), direction = get_guard_info(area)
    width, height = len(area[row]), len(area)
    area[row][col] = VISITED_SYMBOL

    guard_in_area = True
    while guard_in_area:
        guard_in_area, direction, (row, col) = move_guard(area, direction, row, col, width, height)

    return sum([row.count(VISITED_SYMBOL) for row in area])


def part2(content: str) -> int:
    area = parse_input(content)

    (row, col), direction = get_guard_info(area)
    initial_row, initial_col, initial_direction = row, col, direction
    width, height = len(area[row]), len(area)

    guard_in_area = True
    while guard_in_area:
        guard_in_area, direction, (row, col) = move_guard(area, direction, row, col, width, height)

    count = 0
    for i, row in enumerate(area):
        for j, tile in enumerate(row):
            # if i == initial_row and j == initial_col:  # this check isn't needed
            #     continue
            if tile != VISITED_SYMBOL:
                continue

            area2 = [x[:] for x in area]
            area2[i][j] = OBSTRUCTION_SYMBOL

            row, col, direction = initial_row, initial_col, initial_direction
            area2[row][col] = VISITED_SYMBOL

            prev_positions = set()
            prev_pos = ""
            steps = 0
            guard_in_area = True

            while guard_in_area:
                steps += 1
                guard_in_area, direction, (row, col) = move_guard(area2, direction, row, col, width, height)
                position = f"{row}{col}{direction}"
                # print(position, prev_positions)
                # FUCK ME, I DID NOT JUST DO THIS
                # THIS IS SO MUCH WORSE THAN JUST A NORMAL BRUTEFORCE
                if position != prev_pos and position in prev_positions and steps > 10000:
                    # print("CYCLE")
                    # for i1, r in enumerate(area2):
                    #     for j1, t in enumerate(r):
                    #         if t == "X":
                    #             area2[i1][j1] = "-"
                    # print("_____________________")
                    # print_area(area2)

                    count += 1
                    break
                else:
                    prev_pos = position
                    prev_positions.add(position)

    return count


print(f"Part 1: {part1(read_input(__file__))}")  # 5212
print(f"Part 2: {part2(read_input(__file__))}")  # 1767
