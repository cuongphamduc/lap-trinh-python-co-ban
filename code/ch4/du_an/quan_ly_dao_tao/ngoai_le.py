"""Các ngoại lệ của chương trình quản lý đào tạo."""


class LoiQuanLy(Exception):
    """Lớp cha của mọi lỗi nghiệp vụ."""


class DiemKhongHopLe(LoiQuanLy):
    def __init__(self, diem: float) -> None:
        super().__init__(f"Điểm phải thuộc đoạn [0, 10], nhận được {diem}")
        self.diem = diem


class TrungMaSinhVien(LoiQuanLy):
    def __init__(self, ma_sv: str) -> None:
        super().__init__(f"Mã sinh viên {ma_sv} đã tồn tại")
        self.ma_sv = ma_sv
