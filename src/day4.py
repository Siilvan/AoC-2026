with open("../inputs/input_4.txt") as f:
    REAL_BARCODES = [line.strip() for line in f]
BIG_REAL_CODE = "".join(REAL_BARCODES)

BARCODES_TEST = [
    "rgbrgbrgbr",
    "?rv",
    "o??v???y",
    "??bg?v??",
    "??b?????",
    "???",
    "ab",
]
BIG_TEST_CODE = "rro???g?g?????r???????g???yy?v?o???vb?g???y??v?or????r?o????????r??v?r"

CODES = REAL_BARCODES
BIG_CODE = BIG_REAL_CODE

def check_pos(code: str, group_len: int, idx: int) -> tuple[str, bool]:
    i = 0
    pos: int
    curr: str = "?"
    prev: str = "?"
    while ((pos := idx + (group_len * i)) < len(code)):
        i += 1
        if curr != "?":
            prev = curr
        if code[pos] != "?":
            curr = code[pos]
        if (prev == "?"):
            continue
        elif (curr == "?"):
            continue
        elif (prev != curr):
            return (curr, False)
    return (curr, True)


def groups(code: str) -> tuple[int, str]:
    group_len = 1
    while group_len <= len(code):
        to_print: str = ""
        for pos in range(group_len):
            color, works = check_pos(code, group_len, pos)
            if works:
                to_print += color
            else:
                break
        if works:
            return (group_len, to_print)
        group_len += 1
    return (group_len, to_print)


def print_check(code: str, result: str, op_len: int) -> None:
    res_len = 0
    idx = 0
    print(f"REAL: {code}")
    print("MINE: ", end ="")
    while res_len < len(code):
        if idx == len(result):
            idx = 0
        if result[idx] == "?":
            print("r", end="")
        else:
            print(f"{result[idx]}", end="")
        res_len += 1
        idx += 1
    print(f"\nOPERATIONS: {op_len}")

def code_list() -> None:
    total = 0
    for code in CODES:
        res_count, res_str = groups(code)
        total += res_count
        # print_check(code, res_str, res_count)
    print(total)

def big_code() -> None:
    res_count, res_str = groups(BIG_CODE)
    print(res_count)

def main() -> None:
    # code_list()
    big_code()

if __name__ == "__main__":
    main()