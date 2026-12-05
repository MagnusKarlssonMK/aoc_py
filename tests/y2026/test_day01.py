from aoc_py.y2026.day01 import solve_parts

TEST_OFFICIAL_1 = """57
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

# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "186276"


# ----------- Part 2 ------------


def test_part2_official_1() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "193050"
