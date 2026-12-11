from pathlib import Path
import math

INPUT_PATH = Path(__file__).with_name("input.txt")

with INPUT_PATH.open() as f:
    LIGHTS = [line.strip() for line in f]


def CreateNeighboursDict(lights: list[str]) -> dict[int, set[int]]:
    neighbours_dict: dict[int, set[int]] = {}
    for line in lights:
        light, temp = line.split("-")
        light = int(light)
        neighbours = [int(n) for n in temp.split(",")]
        for n in neighbours:
            neighbours_dict.setdefault(light, set()).add(n)
            neighbours_dict.setdefault(n, set()).add(light)
    return neighbours_dict


def top_row(grid: list[list[int]], placed: set[int], n_dict: dict[int, set[int]]) -> None:
    corner = next(key for key, neighbours in n_dict.items() if len(neighbours) == 2)
    grid[0].append(corner)
    placed.add(corner)
    for i in range(1, math.isqrt(len(n_dict))):
        neighbours = n_dict[grid[0][i - 1]]
        for n in neighbours:
            if len(n_dict[n]) < 4 and n not in placed:
                pick = n
        grid[0].append(pick)
        placed.add(pick)


def CreateGrid(n_dict: dict[int, set[int]]) -> list[list[int]]:
    grid: list[list[int]] = [[]]
    placed: set[int] = set()
    side = math.isqrt(len(n_dict))
    top_row(grid, placed, n_dict)
    for y in range(1, side):
        grid.append([])
        for x in range(side):
            pick = next(val for val in n_dict[grid[y - 1][x]] if val not in placed)
            grid[y].append(pick)
            placed.add(pick)
    return grid


def find_coords(grid: list[list[int]], target: int) -> tuple[int, int] | None:
    for y, row in enumerate(grid):
        for x, value in enumerate(row):
            if value == target:
                return (x, y)
    return None


def orient(coords: list[tuple[int, int]]) -> tuple[int, int] | None:
    goals = [(47, 30), (29, 59), (56, 35)]
    for swap in [False, True]:
        for sign_x in [1, -1]:
            for sign_y in [1, -1]:
                turned = []
                for x, y in coords:
                    if swap:
                        x, y = y, x
                    turned.append((x * sign_x, y * sign_y))

                shift_x = goals[0][0] - turned[0][0]
                shift_y = goals[0][1] - turned[0][1]
                moved = [(x + shift_x, y + shift_y) for x, y in turned]

                if moved[:3] == goals:
                    return moved[3]
    return None


def main() -> None:
    neighbours_dict: dict[int, set[int]] = CreateNeighboursDict(LIGHTS)
    grid = CreateGrid(neighbours_dict)
    mid = len(grid) // 2
    mid_light = grid[mid][mid]
    print(f"RESULT PART 1: {mid_light}")
    #part 2
    coords: list[tuple[int, int]] = []
    for val in [1, 2, 3, 2026]:
        coords.append(find_coords(grid, val))
    res = orient(coords)
    print(f"RESULT PART 2: {res}")


if __name__ == "__main__":
    main()