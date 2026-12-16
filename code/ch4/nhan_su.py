class Nguoi:
    """Lớp cha: thông tin chung của mọi người trong trường."""

    def __init__(self, ho_ten: str, nam_sinh: int) -> None:
        self.ho_ten = ho_ten
        self.nam_sinh = nam_sinh

    def tuoi(self, nam_hien_tai: int) -> int:
        return nam_hien_tai - self.nam_sinh

    def gioi_thieu(self) -> str:
        return f"Tôi là {self.ho_ten}, sinh năm {self.nam_sinh}."

    def __repr__(self) -> str:
        return f"{type(self).__name__}({self.ho_ten!r})"


class SinhVien(Nguoi):
    """Lớp con: sinh viên là một người, có thêm mã số và điểm."""

    def __init__(self, ho_ten: str, nam_sinh: int, ma_sv: str) -> None:
        super().__init__(ho_ten, nam_sinh)     # phần chung: nhờ lớp cha
        self.ma_sv = ma_sv                     # phần riêng của sinh viên
        self.diem: list[float] = []

    def diem_tb(self) -> float:                # phương thức mới
        return sum(self.diem) / len(self.diem) if self.diem else 0.0

    def gioi_thieu(self) -> str:               # mở rộng phương thức cha
        return f"{super().gioi_thieu()} Mã sinh viên: {self.ma_sv}."


class GiangVien(Nguoi):
    """Lớp con: giảng viên là một người, thuộc một bộ môn."""

    def __init__(self, ho_ten: str, nam_sinh: int, bo_mon: str) -> None:
        super().__init__(ho_ten, nam_sinh)
        self.bo_mon = bo_mon

    def gioi_thieu(self) -> str:               # ghi đè hoàn toàn
        return f"Tôi là giảng viên {self.ho_ten}, bộ môn {self.bo_mon}."
