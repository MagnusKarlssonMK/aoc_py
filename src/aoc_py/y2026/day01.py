"""
# 2025 day 01 - Secret Entrance

Straightforward; make a counter dict, sort by value and then pick out the first and last three
values.

The puzzle description does not specify how to handle potential ties for third place, so it is
assumed that the input is constructed in a way that this doesn't happen.
"""


class InputData:
    def __init__(self, s: str) -> None:
        self.__ids = [int(n) for n in s.splitlines()]

    def solve(self) -> tuple[int, int]:
        counts: dict[int, int] = {}
        for id in self.__ids:
            counts[id] = counts.get(id, 0) + 1
        sorted_ids = sorted(
            [(id, count) for id, count in counts.items()], key=lambda x: x[1]
        )
        p1 = sorted_ids[-1][0] * sorted_ids[-2][0] * sorted_ids[-3][0]
        p2 = sorted_ids[0][0] * sorted_ids[1][0] * sorted_ids[2][0]
        return p1, p2


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    r1, r2 = p.solve()
    if part in (None, 1):
        p1 = str(r1)
    if part in (None, 2):
        p2 = str(r2)

    return p1, p2
