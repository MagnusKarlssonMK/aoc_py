"""
# 2025 day 4 - Perilous Pier

We don't need to actually figure out the colors to fill the question marks with; it's enough to
simply try a chunk size and, for each position within the chunk, check that all colors found at
that position across all chunks are compatible.
"""


def minimum_instructions(colors: str) -> int:
    maxlen = len(colors)
    for n in range(1, maxlen):
        valid = True
        for i in range(n):
            known = "0"
            for color in colors[i::n]:
                if color == "?":
                    continue
                if known == "0":
                    known = color
                elif known != color:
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

    def solve_part1(self) -> int:
        return sum([minimum_instructions(b) for b in self.__barcodes])

    def solve_part2(self) -> int:
        return minimum_instructions(self.__mega_barcode)


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.solve_part1())
    if part in (None, 2):
        p2 = str(p.solve_part2())

    return p1, p2
