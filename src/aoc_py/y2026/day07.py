"""
# 2026 day 7 - Lava Flows
"""

from fractions import Fraction

from aoc_py.util.point import Point


class Equation:
    lhs: dict[str, Fraction]
    rhs: dict[Point, Fraction]

    def __init__(self, s: str) -> None:
        def parse_point(p: str) -> Point:
            x, y = p.split(",")
            return Point(int(x), int(y))

        self.lhs = {}
        self.rhs = {}
        match s.split():
            case n1, "is", "at", p:
                self.lhs[n1] = Fraction(1)
                self.rhs[parse_point(p)] = Fraction(1)
            case n1, "is", p, "from", n2:
                self.lhs[n1] = Fraction(1)
                self.lhs[n2] = Fraction(-1)
                self.rhs[parse_point(p)] = Fraction(1)
            case n1, "is", "between", n2, "and", n3:
                self.lhs[n1] = Fraction(2)
                self.lhs[n2] = Fraction(-1)
                self.lhs[n3] = Fraction(-1)
            case _:
                pass

    def get_pivot_and_normalize(self) -> str | None:
        """Selects any non-zero key in `lhs` as pivot, normalizes it to 1 and returns the key.
        Returns `None` if no non-zero keys."""
        pivot = next((k for k, v in self.lhs.items() if v), None)
        if pivot is not None:
            n = self.lhs[pivot]
            for k in self.lhs:
                self.lhs[k] /= n
            for k in self.rhs:
                self.rhs[k] /= n
        return pivot

    def clear_pivot(self, other: Equation, pivot: str) -> None:
        """If pivot is a non-zero key, subtracts all keys/value from other multiplied with the pivots value."""
        n = self.lhs.pop(pivot, None)  # single lookup+remove; this is the multiplier
        if n is None:
            return

        for k, v in other.lhs.items():
            if k == pivot:
                continue
            if cur := self.lhs.get(k):
                if val := cur - n * v:
                    self.lhs[k] = val
                else:
                    del self.lhs[k]
            else:
                self.lhs[k] = -n * v

        for k, v in other.rhs.items():
            if cur := self.rhs.get(k):
                if val := cur - n * v:
                    self.rhs[k] = val
                else:
                    del self.rhs[k]
            else:
                self.rhs[k] = -n * v

    def calculate_rhs(self) -> str:
        x = sum((c * Fraction(p.x, 1) for p, c in self.rhs.items()), Fraction(0))
        y = sum((c * Fraction(p.y, 1) for p, c in self.rhs.items()), Fraction(0))
        if x.denominator != 1 or y.denominator != 1:
            raise ValueError(f"non-integer result: {x}, {y}")
        return f"{x.numerator},{y.numerator}"


class InputData:
    _equations: list[Equation]

    def __init__(self, s: str) -> None:
        # Note: sort equations by number of keys in lhs (ascending order) to make sure we process
        # all the already solved equations (..."at"...) first
        self._equations = sorted(
            [Equation(line) for line in s.splitlines()], key=lambda x: len(x.lhs)
        )

    def _solved_value(self, name: str) -> str | None:
        for equation in self._equations:
            if equation.lhs == {name: Fraction(1)}:
                return equation.calculate_rhs()
        return None

    def solve(self) -> tuple[str, str]:
        for pivot_equation in self._equations:
            if pivot := pivot_equation.get_pivot_and_normalize():
                for e in self._equations:
                    if e is pivot_equation:
                        continue
                    e.clear_pivot(pivot_equation, pivot)
        return (
            self._solved_value("SHOVEL") or "-1",
            self._solved_value("X") or "-1",
        )


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    r1, r2 = p.solve()
    if part in (None, 1):
        p1 = r1
    if part in (None, 2):
        p2 = r2

    return p1, p2
