"""
# 2026 day 8 - Word Pass
"""

from math import isqrt
from typing import Final


class InputData:
    _P2_OFFSET: Final = 100_000_000_000_000
    _seed: str
    _start: int
    _length: int

    def __init__(self, s: str) -> None:
        lines = s.splitlines()
        self._seed = lines[0].split()[-1]
        self._start = int(lines[1].split()[-1])
        self._length = int(lines[2].split()[-1])

    def password(self, offset: int) -> str:
        start = self._start + offset - 1
        end = start + self._length
        seed_size = len(self._seed)
        pwd = ""
        for i in range(start, end):
            j = i
            while j >= seed_size:
                j -= seed_size
                n = -(-isqrt(1 + 8 * j) // 2)
                total = n * (n - 1) // 2
                j = 2 * (n - 1) + total - j
            pwd += self._seed[j]
        return pwd

    def solve_part1(self) -> str:
        return self.password(0)

    def solve_part2(self) -> str:
        return self.password(self._P2_OFFSET)


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = p.solve_part1()
    if part in (None, 2):
        p2 = p.solve_part2()

    return p1, p2
