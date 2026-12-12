from fractions import Fraction

import pytest

from aoc_py.util.point import Point
from aoc_py.y2026.day07 import Equation, solve_parts

TEST_OFFICIAL_1 = """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B"""


# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "10185,13797"


# ----------- Part 2 ------------


def test_part2_official_2() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "-1"


def test_equation_remaining_branches() -> None:
    # Covers the unrecognized-line fallback in Equation.__init__.
    eq = Equation("this is not a valid instruction")
    other = Equation("this is also not valid")

    # Existing terms on both sides: one survives, one cancels out.
    eq.lhs = {"pivot": Fraction(1), "keep": Fraction(3), "drop": Fraction(2)}
    other.lhs = {"pivot": Fraction(1), "keep": Fraction(1), "drop": Fraction(2)}

    eq.rhs = {Point(1, 0): Fraction(3), Point(2, 0): Fraction(2)}
    other.rhs = {Point(1, 0): Fraction(1), Point(2, 0): Fraction(2)}

    eq.clear_pivot(other, "pivot")

    assert eq.lhs == {"keep": Fraction(2)}
    assert eq.rhs == {Point(1, 0): Fraction(2)}

    # Covers calculate_rhs() rejecting a non-integer coordinate.
    eq.rhs = {Point(1, 0): Fraction(1, 2)}
    with pytest.raises(ValueError, match="non-integer result"):
        _ = eq.calculate_rhs()
