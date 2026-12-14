from pathlib import Path
from math import isqrt

INPUT_PATH = Path(__file__).with_name("input.txt")

with INPUT_PATH.open() as f:
    INPUT = [line.strip() for line in f]


def get_pos(idx: int, curr_len: int) -> int:
    dist = idx - curr_len
    step = isqrt(2 * dist)
    if step * (step + 1) // 2 < dist:
        step += 1
    prev = curr_len + (step - 1) * step // 2
    start_new = prev + 1
    i = idx - start_new
    end = step * 2 - 1
    return end - i


def solve_pass(seed: str, start: int, pass_len: int) -> str:
    password = ""
    for i in range(start, start + pass_len):
        pos = i
        while pos > len(seed):
            pos = get_pos(pos, len(seed))
        password += seed[pos - 1]
    return(password)


def main() -> None:
    seed = INPUT[0].split()[1]
    start = int(INPUT[1].split()[2])
    pass_len = int(INPUT[2].split()[2])
    solution = solve_pass(seed, start, pass_len)
    print(f"PART 1 SOLUTION: {solution}")
    solution_2 = solve_pass(seed, start + 100000000000000, pass_len)
    print(f"PART 2 SOLUTION: {solution_2}")



if __name__ == "__main__":
    main()