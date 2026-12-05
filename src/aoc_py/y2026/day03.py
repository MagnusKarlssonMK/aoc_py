"""
# 2025 day 3 - Foggy Forest
"""

from aoc_py.util.grid import Grid
from aoc_py.util.point import Point


class InputData:
    def __init__(self, s: str) -> None:
        self.__forest = Grid(s)

    def trees_in_row(self, y: int) -> list[Point]:
        return [
            self.__forest.get_point(i)
            for i in range(y * self.__forest.x_max, (y + 1) * self.__forest.x_max)
            if self.__forest.elements[i] == "#"
        ]

    def is_tree(self, p: Point) -> bool:
        return self.__forest.get_element(p) == "#"

    def is_square(self, p1: Point, p2: Point) -> bool:
        side = (p2 - p1).rotate_right()
        return self.is_tree(p1 + side) and self.is_tree(p2 + side)

    def solve_part1(self) -> int:
        squares = 0
        for y in range(self.__forest.y_max - 1):
            row = self.trees_in_row(y)
            for i, p1 in enumerate(row):
                for p2 in row[i + 1 :]:
                    if self.is_square(p1, p2):
                        squares += 1
        return squares

    def solve_part2(self) -> int:
        squares = 0
        trees = [p for p in self.__forest.enumerate_filtered_points("#")]
        # Note: trees are row-major, so p2.y >= p1.y is guaranteed
        for i, p1 in enumerate(trees):
            for p2 in trees[i + 1 :]:
                if p2.x > p1.x and self.is_square(p1, p2):
                    squares += 1
        return squares


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.solve_part1())
    if part in (None, 2):
        p2 = str(p.solve_part2())

    return p1, p2
