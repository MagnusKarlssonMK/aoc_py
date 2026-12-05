from aoc_py.y2026.day02 import solve_parts

# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts("obbvb", 1)
    assert p1 == "16"
    p1, _ = solve_parts("roygbv", 1)
    assert p1 == "11"
    p1, _ = solve_parts("vbgyor", 1)
    assert p1 == "30"
    p1, _ = solve_parts("vvvvvv", 1)
    assert p1 == "35"


# ----------- Part 2 ------------


def test_part2_official_1() -> None:
    _, p2 = solve_parts("rybryb", 2)
    assert p2 == "32"
    _, p2 = solve_parts("vrvbvg", 2)
    assert p2 == "33"
    _, p2 = solve_parts("groovyyoyo", 2)
    assert p2 == "55"
    _, p2 = solve_parts("roygbvroygbvroygbv", 2)
    assert p2 == "103"
