from aoc_py.y2026.day05 import Button, solve_parts

TEST_OFFICIAL_1 = """[9] [*9] [/2] [1->9] [oct] [bksp]"""


def test_button_preses() -> None:
    b = Button("[3]")
    assert b.press(1) == 13
    assert b.press(2456) == 2456
    b = Button("[*3]")
    assert b.press(4) == 12
    assert b.press(9876) == 9876
    b = Button("[/3]")
    assert b.press(23) == 7
    b = Button("[3->7]")
    assert b.press(3732) == 7772
    b = Button("[0->7]")
    assert b.press(0) == 7
    b = Button("[octal]")
    assert b.press(123) == 173
    assert b.press(173) == 255
    assert b.press(9999) == 9999
    b = Button("[bksp]")
    assert b.press(26) == 2


# ----------- Part 1 ------------


def test_part1_official_1() -> None:
    p1, _ = solve_parts(TEST_OFFICIAL_1, 1)
    assert p1 == "4268"


# ----------- Part 2 ------------


def test_part2_official_2() -> None:
    _, p2 = solve_parts(TEST_OFFICIAL_1, 2)
    assert p2 == "35332647"
