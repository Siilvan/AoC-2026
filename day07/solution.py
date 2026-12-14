from pathlib import Path

INPUT_PATH = Path(__file__).with_name("input_2.txt")

with INPUT_PATH.open() as f:
    INPUT = [line.strip() for line in f]


def solve_key(key: str, instruct: dict) -> tuple[float]:
    kind, args = instruct[key]
    if kind == "at":
        return (args[0], args[1])
    elif kind == "between":
        x_1, y_1 = solve_key(args[0], instruct)
        x_2, y_2 = solve_key(args[1], instruct)
        res_x = (x_1 + x_2) / 2
        res_y = (y_1 + y_2) / 2
        return (res_x, res_y)
    elif kind == "offset":
        start_x, start_y = solve_key(args[0], instruct)
        res = (start_x + args[1], start_y + args[2])
        return res
    else:
        raise Exception(f"Something went wrong {kind, args}")


def parse_instructions(lines: list[str]):
    result = {}
    for line in lines:
        key, instruct = line.split(maxsplit=1)
        splitted = instruct.split()
        if "between" in instruct:
            result[key] = ("between", (splitted[2], splitted[4]))
        elif "at" in instruct:
            coords = splitted[2].split(",")
            result[key] = ("at", (int(coords[0]), int(coords[1])))
        else:
            offset = splitted[1].split(",")
            result[key] = ("offset", (splitted[3], int(offset[0]), int(offset[1])))
    return result


def main() -> None:
    instructions = parse_instructions(INPUT)
    shovel_location = solve_key("SHOVEL", instructions)
    print(f"PART 1 RESULT: {shovel_location}")


if __name__ == "__main__":
    main()
