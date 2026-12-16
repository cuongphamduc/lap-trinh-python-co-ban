from dataclasses import dataclass


class DiemA:
    def __init__(self, x: int, y: int) -> None:
        self.x = x
        self.y = y


@dataclass
class DiemB:
    x: int
    y: int


print(DiemA(1, 2) == DiemA(1, 2))
print(DiemB(1, 2) == DiemB(1, 2))
print(DiemB(1, 2))
