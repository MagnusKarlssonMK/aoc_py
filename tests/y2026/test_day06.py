import pytest

from aoc_py.util.point import Point
from aoc_py.y2026.day06 import solve_parts

TEST_OFFICIAL_1 = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3"""

# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "6"


# ----------- Part 2 ------------


def test_part2_official_2(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setattr("aoc_py.y2026.day06.ID_ONE", Point(11, 20))
    monkeypatch.setattr("aoc_py.y2026.day06.ID_TWO", Point(10, 22))
    monkeypatch.setattr("aoc_py.y2026.day06.ID_THREE", Point(12, 20))
    monkeypatch.setattr("aoc_py.y2026.day06.P2_TARGET", "7")
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "12,22"
    # Impossible pattern makes the final matching fail
    monkeypatch.setattr("aoc_py.y2026.day06.ID_ONE", Point(9, 20))
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "-1"
    # Target value doesn't exist and makes the point find() call fail
    monkeypatch.setattr("aoc_py.y2026.day06.P2_TARGET", "9999")
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "-1"
