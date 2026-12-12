from aoc_py.y2026.day08 import solve_parts

TEST_OFFICIAL_1 = """Seed: abcde
Password start: 60
Password length: 8"""

# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "dceacbed"


# ----------- Part 2 ------------


def test_part2_official_1() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "edebcaac"
