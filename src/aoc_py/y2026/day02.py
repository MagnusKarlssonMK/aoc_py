"""
# 2025 day 02 - Fulminating Farmland

## Part 1

Just step through the input colors and calculate the distance. The main tricky thing is to keep in
mind that the modulo will wrap around to 6 rather than 0; moving to the same color will not make us
stay on the same spot.

## Part 2

There is actually no need to rearrange anything; the maximum distance will be achieved by moving to
waypoints with the same color as long as possible, then moving to the color furthest away (which is
in backwards order). So if we were to rearrange the input the result would be grouped in the order
`r,v,b,g,y,o`. So its essentially a sorting function. But we can get the answer by simply counting
the number of waypoints of the same color (n) instead, and then calculate the maximum distance from
`6 * (n - 1)` for each color, and then adding the distance from moving from one color to the next.
"""

from typing import Final

COLOR_MAP: Final = {"r": 0, "o": 1, "y": 2, "g": 3, "b": 4, "v": 5}
NBR_COLORS: Final = len(COLOR_MAP)


def move_to_color(f: int, t: int) -> int:
    a = (NBR_COLORS + t - f) % NBR_COLORS
    return NBR_COLORS if a == 0 else a


class InputData:
    def __init__(self, s: str) -> None:
        self.__colors = [COLOR_MAP[c] for c in s]

    def solve_part1(self) -> int:
        steps = 0
        current = 0
        for to_color in self.__colors:
            steps += move_to_color(current, to_color)
            current = to_color
        return steps

    def solve_part2(self) -> int:
        steps = 0
        counts = [0] * NBR_COLORS
        counts[0] = 1  # We start at 'r'
        for color in self.__colors:
            counts[color] += 1

        # Add the steps between waypoints of same color
        for c in counts:
            if c > 0:
                steps += NBR_COLORS * (c - 1)

        # Add the steps between transitions
        current_color = (
            0  # Start at 'r'; the maximum distance will be to follow the reverse order
        )
        for color, count in reversed(list(enumerate(counts))):
            if count > 0 and color > 0:
                steps += move_to_color(current_color, color)
                current_color = color
        return steps


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.solve_part1())
    if part in (None, 2):
        p2 = str(p.solve_part2())

    return p1, p2
