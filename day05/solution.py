BUTTONS = ["9", "*9", "/2", "1->9", "oct", "bksp"]


def apply_button(btn: str, nbr: int) -> int:
    if btn == "bksp":
        return nbr // 10
    if btn == "oct":
        return int(oct(nbr)[2:])
    if btn.find("->") >= 0:
        str_n = str(nbr)
        vals = btn.split("->")
        str_n = str_n.replace(vals[0], vals[1])
        return int(str_n)
    if btn[0] == "*":
        return nbr * int(btn[1:])
    if btn[0] == "/":
        return nbr // int(btn[1:])
    if btn[0].isdigit():
        str_n = str(nbr)
        str_n += btn
        return int(str_n)


def brute_force(btns: list[str], nbrs: set[int], og_nbr: int, count: int):
    if count == 3:
        return None
    for button in btns:
        new_nbr = apply_button(button, og_nbr)
        nbrs.add(new_nbr)
        brute_force(btns, nbrs, new_nbr, count + 1)


def try_each(btns: list[str], nbrs: set[int], curr: int, to_do: set[int]) -> None:
    for button in btns:
        res = apply_button(button, curr)
        if len(str(res)) > 4:
            continue
        if res not in nbrs:
            nbrs.add(res)
            to_do.add(res)


def main() -> None:
    nbrs = set()
    brute_force(BUTTONS, nbrs, 0, 0)
    print(f"\nSUM RESULT PART 1: {sum(nbrs)}")
    # PART 2
    nbrs_2: set[int] = {0}
    to_do: set[int] = {0}
    while to_do:
        try_each(BUTTONS, nbrs_2, to_do.pop(), to_do)
    print(f"\nSUM RESULT PART 2: {sum(nbrs_2)}")


if __name__ == "__main__":
    main()