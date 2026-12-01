TEST_STRING = """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""

from aoc_py.y2026.day01 import solve_parts

# ----------- Part 1 ------------


def test_part1_1() -> None:
    p1, _ = solve_parts(TEST_STRING, 1)
    assert p1 == "186276"


# ----------- Part 2 ------------


def test_part2_1() -> None:
    _, p2 = solve_parts(TEST_STRING, 2)
    assert p2 == "193050"
