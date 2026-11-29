"""
2022 day 10 - Cathode-Ray Tube
"""

from dataclasses import dataclass
from enum import Enum
from typing import Final

from aoc_py.util.grid import Grid
from aoc_py.util.point import Point

CHECKPOINTS: Final = (20, 60, 100, 140, 180, 220)


class Instruction(Enum):
    NOOP = "noop"
    ADDX = "addx"


@dataclass(frozen=True)
class Line:
    instr: Instruction
    value: int = -1


class InputData:
    def __init__(self, s: str) -> None:
        self.__program: list[Line] = []
        for line in s.splitlines():
            parts = line.split()
            if len(parts) == 1:
                self.__program.append(Line(Instruction(parts[0])))
            else:
                self.__program.append(Line(Instruction(parts[0]), int(parts[1])))

    def get_p1(self) -> int:
        def checkpoint_weight(cycle: int) -> int:
            return cycle if cycle in CHECKPOINTS else 0

        result = 0
        reg_x = 1
        cyclenbr = 0
        for p in self.__program:
            if p.instr == Instruction.NOOP:
                cyclenbr += 1
                result += reg_x * checkpoint_weight(cyclenbr)
            elif p.instr == Instruction.ADDX:
                cyclenbr += 1
                result += reg_x * checkpoint_weight(cyclenbr)
                cyclenbr += 1
                result += reg_x * checkpoint_weight(cyclenbr)
                reg_x += p.value
        return result

    def get_p2(self) -> str:
        crt = Grid.new(40, 6, ".")

        def update_crt(cycle: int, x: int) -> None:
            value = "#" if abs(x - (cycle % 40)) <= 1 else "."
            crt.set_point(Point(x=cycle % 40, y=cycle // 40), value)

        reg_x = 1
        cyclenbr = 0
        for p in self.__program:
            if p.instr == Instruction.NOOP:
                update_crt(cyclenbr, reg_x)
                cyclenbr += 1
            elif p.instr == Instruction.ADDX:
                update_crt(cyclenbr, reg_x)
                cyclenbr += 1
                update_crt(cyclenbr, reg_x)
                cyclenbr += 1
                reg_x += p.value
        return str(crt)


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    if part in (None, 1):
        p1 = str(p.get_p1())
    if part in (None, 2):
        p2 = p.get_p2()

    return p1, p2
