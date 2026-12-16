"""Lớp cơ sở Nguoi."""


class Nguoi:
    def __init__(self, ho_ten: str, nam_sinh: int) -> None:
        self.ho_ten = ho_ten
        self.nam_sinh = nam_sinh

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.ho_ten!r})"
