"""
2025 day 02 - Fulminating Farmland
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

    def get_p1(self) -> int:
        steps = 0
        current = 0
        for to_color in self.__colors:
            steps += move_to_color(current, to_color)
            current = to_color
        return steps

    def get_p2(self) -> int:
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
        p1 = str(p.get_p1())
    if part in (None, 2):
        p2 = str(p.get_p2())

    return p1, p2
