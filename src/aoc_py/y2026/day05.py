"""
# 2025 day 5 - Rhythmic Factory

Solves both parts in one pass by using a simple BFS to keep pressing buttons as long as a number
not yet seen is generated, while keeping track of the number of presses made. Keep track of the sum
for each part, increasing the one for part 1 only when the number of presses made is less than or
equal to three.

## Assumptions

- `Append` adds a digit at the right side (end of) current value. Puzzle description is not
  entirely clear on this, as it is only using 9's in the example. This behavior matches the result
  with the example input.
- All numbers in the button inputs are single digits. The multiply example in the puzzle
  description uses `11`, but it never seems to occur in real input. Current parser will reject any
  input with multiple digits.
"""

from enum import Enum


class ButtonType(Enum):
    APPEND = 1
    MULTIPLY = 2
    DIVIDE = 3
    REPLACE = 4
    OCTAL = 5
    BACKSPACE = 6


class Button:
    __type: ButtonType
    __v1: int = 0
    __v2: int = 0

    def __init__(self, s: str) -> None:
        match s[1]:
            case "*":
                self.__type = ButtonType.MULTIPLY
                self.__v1 = int(s[2])
            case "/":
                self.__type = ButtonType.DIVIDE
                self.__v1 = int(s[2])
            case "b":
                self.__type = ButtonType.BACKSPACE
            case "o":
                self.__type = ButtonType.OCTAL
            case _:
                self.__v1 = int(s[1])
                if "->" in s:
                    self.__type = ButtonType.REPLACE
                    self.__v2 = int(s[4])
                else:
                    self.__type = ButtonType.APPEND

    def press(self, display: int) -> int:
        match self.__type:
            case ButtonType.APPEND:
                n = display * 10 + self.__v1
                return display if n > 9999 else n
            case ButtonType.MULTIPLY:
                n = display * self.__v1
                return display if n > 9999 else n
            case ButtonType.DIVIDE:
                return display // self.__v1
            case ButtonType.REPLACE:
                i = display
                n = 0
                if i == 0:
                    if self.__v1 == 0:
                        n = self.__v2
                else:
                    place = 1
                    while i > 0:
                        digit = i % 10
                        digit = self.__v2 if digit == self.__v1 else digit
                        n += digit * place
                        place *= 10
                        i //= 10
                return n
            case ButtonType.OCTAL:
                i = display
                n = 0
                place = 1
                while i > 0:
                    n += (i % 8) * place
                    i //= 8
                    place *= 10
                return display if n > 9999 else n
            case ButtonType.BACKSPACE:
                return display // 10


class InputData:
    __buttons: list[Button]

    def __init__(self, s: str) -> None:
        self.__buttons = [Button(b) for b in s.split()]

    def solve(self) -> tuple[int, int]:
        seen = [False] * 10_000  # possible display values are 0..=9999
        seen[0] = True
        queue = [0]
        p1 = 0
        p2 = 0

        presses = 0
        while queue:
            presses += 1
            next: list[int] = []
            for display in queue:
                for b in self.__buttons:
                    v = b.press(display)
                    if not seen[v]:
                        seen[v] = True
                        p2 += v
                        if presses <= 3:
                            p1 += v
                        next.append(v)
            queue = next

        return p1, p2


def solve_parts(inputdata: str, part: int | None = None) -> tuple[str, str]:
    p1 = p2 = "-1"
    p = InputData(inputdata)
    r1, r2 = p.solve()
    if part in (None, 1):
        p1 = str(r1)
    if part in (None, 2):
        p2 = str(r2)

    return p1, p2
