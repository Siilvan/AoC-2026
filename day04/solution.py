from pathlib import Path

INPUT_PATH = Path(__file__).with_name("input.txt")

with INPUT_PATH.open() as f:
    BARCODES = [line.strip() for line in f]
BIG_CODE = "".join(BARCODES)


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


def groups(code: str) -> int:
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
            return group_len
        group_len += 1


def code_list() -> int:
    total = 0
    for code in BARCODES:
        res_count = groups(code)
        total += res_count
    print(f"Barcode list result: {total} (part 1)")


def big_code() -> int:
    res_count = groups(BIG_CODE)
    print(f"Big barcode result: {res_count} (part 2)")


def main() -> None:
    code_list()
    big_code()

if __name__ == "__main__":
    main()