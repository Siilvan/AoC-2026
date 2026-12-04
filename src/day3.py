def count_squares(grid: list[str]) -> int:
    rows = len(grid)
    total = 0

    for r, row in enumerate(grid):
        for c1, ch in enumerate(row):
            if ch != "#":
                continue
            for c2 in range(c1 + 1, len(row)):
                if row[c2] != "#":
                    continue
                spacing = c2 - c1
                r2 = r + spacing
                if r2 >= rows:
                    break
                if grid[r2][c1] == "#" and grid[r2][c2] == "#":
                    total += 1

    return total


def main() -> None:
    with open("../inputs/input_3.txt") as f:
        grid = [line.strip() for line in f if line.strip()]
    print(count_squares(grid))


if __name__ == "__main__":
    main()