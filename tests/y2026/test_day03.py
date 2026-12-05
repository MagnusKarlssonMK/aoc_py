from aoc_py.y2026.day03 import solve_parts

TEST_OFFICIAL_1 = """.#..#
.....
.....
.#..#
....."""

TEST_OFFICIAL_2 = """#..#
.##.
.##.
#..#"""

TEST_OFFICIAL_3 = """#.#.#
.....
#.#.#
.....
#.#.#"""

TEST_OFFICIAL_4 = """#####
#####
#####
#####
#####"""

TEST_OFFICIAL_5 = """.#...
....#
.....
#....
...#."""

TEST_OFFICIAL_6 = """..#....
....#..
.#....#
...#...
#....#.
..#....
....#.."""

TEST_OFFICIAL_7 = """#.###
.##.#
##.##
.#.#.
.##.#"""

TEST_OFFICIAL_8 = """#######
#######
#######
#######
#######
#######
#######"""


# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "1"


def test_part1_official_2() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_2, 1)
    assert p1 == "2"


def test_part1_official_3() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_3, 1)
    assert p1 == "5"


def test_part1_official_4() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_4, 1)
    assert p1 == "30"


# ----------- Part 2 ------------


def test_part2_official_5() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_5, 2)
    assert p2 == "1"


def test_part2_official_6() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_6, 2)
    assert p2 == "6"


def test_part2_official_7() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_7, 2)
    assert p2 == "5"


def test_part2_official_8() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_8, 2)
    assert p2 == "196"
