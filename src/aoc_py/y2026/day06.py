"""
# 2026 day 6 - Obscured Airfield

The first step is like building a jigsaw puzzle; backwards from how grid problems usually start, we
have now been given the graph and need to build the grid. We don't know anything about orientation
yet, so put any corner (one of the four nodes with just two neighbors) in point (0,0) and build
from there. Once the grid has been completed, the middle of the grid is easy to find.

For the second part, we need to figure out the orientation based on three given coordinates, which
is quite similar to aligning the orientation of a QR code. Generate all transformations of the
given points and try until it matches the given reference values.
"""

from math import isqrt
from typing import Final

from aoc_py.util.grid import Grid
from aoc_py.util.point import Directions, Point

ID_ONE: Final = Point(47, 30)
ID_TWO: Point = Point(29, 59)
ID_THREE: Point = Point(56, 35)
P2_TARGET: Final = "2026"


class InputData:
    __light_grid: Grid

    def __init__(self, s: str) -> None:
        light_connections: dict[str, set[str]] = {}
        for line in s.splitlines():
            light1, right = line.split("-")
            for light2 in right.split(","):
                if light1 not in light_connections:
                    light_connections[light1] = set()
                light_connections[light1].add(light2)
                if light2 not in light_connections:
                    light_connections[light2] = set()
                light_connections[light2].add(light1)

        # Start building the grid
        nbr_lights = len(light_connections)
        side_len = isqrt(nbr_lights)
        self.__light_grid = Grid.new(side_len, side_len, "0")
        # Find any corner to start with
        start_value, neighbors = next(
            ((k, v) for k, v in light_connections.items() if len(v) == 2)
        )
        self.__light_grid.set_point(Directions.ORIGIN, start_value)
        seen = {start_value}
        # Fill the first row
        for x in range(1, side_len):
            p = Point(x, 0)
            for next_val in neighbors:
                v = light_connections[next_val]
                if len(v) < 4 and next_val not in seen:
                    self.__light_grid.set_point(p, next_val)
                    seen.add(next_val)
                    neighbors = v
                    break

        # Fill the rest of the elements
        for y in range(1, side_len):
            for x in range(side_len):
                p = Point(x, y)
                up_neighbor = p + Directions.UP
                up_val = self.__light_grid.get_element(up_neighbor)
                new_val = ""
                for v in light_connections[up_val]:
                    if v not in seen:
                        new_val = v
                        break
                self.__light_grid.set_point(p, new_val)
                seen.add(new_val)

    def solve_part1(self) -> int:
        mid = len(self.__light_grid.elements) // 2
        return int(self.__light_grid.elements[mid])

    def solve_part2(self) -> str:
        def transforms(p: Point) -> list[Point]:
            return [
                p,  # Original
                Point(-p.x, p.y),  # Vertical flip
                Point(p.x, -p.y),  # Horizontal flip
                Point(-p.x, -p.y),  # Rotate 180
                p.rotate_right(),  # Rotate right
                Point(p.y, p.x),  # Rotate right and horizontal flip
                Point(-p.y, -p.x),  # Rotate right and vertical flip
                p.rotate_left(),  # Rotate left
            ]

        ref_v12 = ID_TWO - ID_ONE
        ref_v13 = ID_THREE - ID_ONE

        pos1 = self.__light_grid.find("1")
        pos2 = self.__light_grid.find("2")
        pos3 = self.__light_grid.find("3")
        pos_target = self.__light_grid.find(P2_TARGET)

        empty = Point(-1, -1)
        if any((pos1 == empty, pos2 == empty, pos3 == empty, pos_target == empty)):
            return "-1"

        v12_candidates = transforms(pos2 - pos1)
        v13_candidates = transforms(pos3 - pos1)
        target_candidates = transforms(pos_target - pos1)

        for v12, v13, v_target in zip(
            v12_candidates, v13_candidates, target_candidates
        ):
            if v12 == ref_v12 and v13 == ref_v13:
                target = ID_ONE + v_target
                return "".join([str(target.x), ",", str(target.y)])

        return "-1"


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.solve_part1())
    if part in (None, 2):
        p2 = p.solve_part2()

    return p1, p2
