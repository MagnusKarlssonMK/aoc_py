"""
2021 day 13 - Transparent Origami

Fold the dots in the order the instructions give them. Folding is not commutative, because the sheet
shrinks as it goes, so each fold line is only reached by the paper as it stands at that point;
reversing the list gives a different answer. Dots that land on the same cell collapse into one, so the
count can fall at any fold. Part 1 reports that count after the first fold, and Part 2 renders the
sheet once every fold has been applied. The rendered size comes from the fold lines rather than from
the dots, so a sheet can be larger than the dots sitting on it, and an input has to fold along both
axes for both dimensions to be set.
"""

from aoc_py.util.grid import Grid
from aoc_py.util.point import Point


class InputData:
    def __init__(self, rawstr: str) -> None:
        points, foldings = rawstr.split("\n\n")
        self.__initialdots = {Point.from_str(ps) for ps in points.splitlines()}
        self.__foldings = [
            (left.split()[2], int(right))
            for left, right in [line.split("=") for line in foldings.splitlines()]
        ]

    def solve(self) -> tuple[int, str]:
        dots = set(self.__initialdots)
        width = max([d.x for d in dots])
        height = max([d.y for d in dots])
        p1 = 0
        for idx, fold in enumerate(self.__foldings):
            new_dots: set[Point] = set()
            axis, value = fold
            if axis == "x":
                for d in dots:
                    if d.x > value:
                        new_dots.add(Point(2 * value - d.x, d.y))
                    else:
                        new_dots.add(d)
                width = value
            else:  # y
                for d in dots:
                    if d.y > value:
                        new_dots.add(Point(d.x, 2 * value - d.y))
                    else:
                        new_dots.add(d)
                height = value
            dots = new_dots
            if idx == 0:
                p1 = len(dots)
        grid = Grid.new(width, height, ".")
        for dot in dots:
            grid.set_point(dot, "#")
        return p1, str(grid)


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    r1, r2 = p.solve()
    if part in (None, 1):
        p1 = str(r1)
    if part in (None, 2):
        p2 = r2

    return p1, p2
