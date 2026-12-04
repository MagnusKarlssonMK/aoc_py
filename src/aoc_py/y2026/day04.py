"""
2025 day 4 - Perilous Pier

We don't need to actually figure out the colors to fill the question marks with; it's enough to
simply try a chunk size, scan all the generated chunks and see whether all colors in every position
is compatible.
"""

import itertools


def minimum_instructions(colors: str) -> int:
    maxlen = len(colors)

    for n in range(1, maxlen):
        seen = ["0"] * n  # 0 means "no known color yet"
        valid = True

        for chunk in itertools.batched(colors, n):
            for i, color in enumerate(chunk):
                if color == "?":
                    continue
                if seen[i] == "0":
                    seen[i] = color
                elif seen[i] != color:
                    valid = False
                    break

            if not valid:
                break
        if valid:
            return n
    return maxlen


class InputData:
    def __init__(self, s: str) -> None:
        self.__barcodes = s.splitlines()
        self.__mega_barcode = "".join(s.splitlines())

    def get_p1(self) -> int:
        return sum([minimum_instructions(b) for b in self.__barcodes])

    def get_p2(self) -> int:
        return minimum_instructions(self.__mega_barcode)


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.get_p1())
    if part in (None, 2):
        p2 = str(p.get_p2())

    return p1, p2
