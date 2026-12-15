from pathlib import Path

INPUT_PATH = Path(__file__).with_name("input.txt")

with INPUT_PATH.open() as f:
    INPUT = [list(line.strip()) for line in f]

N, E, S, W = 1, 2, 4, 8

TILE_CHARS = {0: "#", 5: "|", 10: "-", 6: "F", 12: "7",  3: "L", 9: "J"}

TILE_VALUES = {char: val for val, char in TILE_CHARS.items()}
TTP_VALUES = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def known_tiles(grid: list[list[int]], board: list[list[str]]) -> None:
    """Copy the tiles given in the puzzle input into the bitmask grid.

    For every cell whose character is a known tile (obstruction or trace),
    store its direction bitmask in `grid`. Damaged cells ('.') are left at
    their default value of 15 (all directions possible).
    """
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            key = board[y][x]
            if key in TILE_VALUES:
                grid[y][x] = TILE_VALUES[key]


def set_tiles(grid: list[list[int]], board: list[list[str]]) -> bool:
    """Turn damaged cells that have been narrowed to a valid shape into tiles.

    For every '.' cell on the board whose mask in `grid` matches a valid
    tile, write that tile's character to the board. Returns True if at least
    one cell was resolved, so the caller knows more deductions may follow.
    """
    change = False
    for y in range(len(grid)):
        for x in range(len(grid[y])):
            val = grid[y][x]
            if board[y][x] == '.' and val in TILE_CHARS:
                board[y][x] = TILE_CHARS[val]
                change = True
    return change


def forced(grid: list[list[int]], board: list[list[str]], y: int, x: int) -> int:
    """Return a mask of the directions that cell (y, x) is certain to connect to.

    A direction is forced only if the neighbor there is already resolved
    (not '.') and its mask has the bit pointing back at (y, x). Unresolved
    neighbors are ignored, since they might not connect.
    """
    mask = 0
    if y > 0 and board[y - 1][x] != "." and grid[y - 1][x] & S:
        mask |= N
    if y < len(grid) - 1 and board[y + 1][x] != "." and grid[y + 1][x] & N:
        mask |= S
    if x > 0 and board[y][x - 1] != "." and grid[y][x - 1] & E:
        mask |= W
    if x < len(grid[y]) - 1 and board[y][x + 1] != "." and grid[y][x + 1] & W:
        mask |= E
    return mask


def init_grid(grid: list[list[int]], board: list[list[str]]) -> None:
    """Deduce as many damaged traces as possible by repeated narrowing.

    Loads the known tiles, then sweeps the board repeatedly. For each '.'
    cell it clears directions that are impossible (board edge, or a neighbor
    that cannot connect back), and if exactly two directions are forced by
    resolved neighbors it keeps only those. Cells that end up with a valid
    two-direction mask are written to the board. Stops when a full sweep
    changes nothing.
    """
    known_tiles(grid, board)
    change = True
    while change:
        before = [row[:] for row in grid]
        for y in range(len(grid)):
            for x in range(len(grid[y])):
                if board[y][x] != ".":
                    continue
                if y == 0 or not grid[y - 1][x] & S:
                    grid[y][x] &= ~N
                if y == len(grid) - 1 or not grid[y + 1][x] & N:
                    grid[y][x] &= ~S
                if x == 0 or not grid[y][x - 1] & E:
                    grid[y][x] &= ~W
                if x == len(grid[y]) - 1 or not grid[y][x + 1] & W:
                    grid[y][x] &= ~E
                f = forced(grid, board, y, x)
                if bin(f).count("1") == 2:
                    grid[y][x] &= f
        board_change = set_tiles(grid, board)
        change = board_change or grid != before


def compute_time(board: list[list[str]]) -> int:
    """Return the total print time of every trace currently on the board.

    Each trace's base time is multiplied by its position factor,
    1 + y + 1000 * x (row adds 1 per tile, column adds 1000 per tile).
    Obstructions and unresolved '.' cells contribute nothing.
    """
    tot = 0
    for y in range(len(board)):
        for x in range(len(board[y])):
            tile = board[y][x]
            if tile not in TTP_VALUES:
                continue
            factor = 1 + y + (x * 1000)
            tot += TTP_VALUES[tile] * factor
    return tot


def main() -> None:
    board = INPUT
    grid: list[list[int]] = [
        [15] * len(board[0]) for _ in range(len(board))
	]
    init_grid(grid, board)
    total = compute_time(board)
    print(total)


if __name__ == "__main__":
    main()
