class LoiQuanLy(Exception):
    """Lớp cha của mọi lỗi do chương trình quản lý sinh viên phát sinh."""


class DiemKhongHopLe(LoiQuanLy):
    def __init__(self, diem: float) -> None:
        super().__init__(f"Điểm phải thuộc đoạn [0, 10], nhận được {diem}")
        self.diem = diem               # giữ lại giá trị gây lỗi


class TrungMaSinhVien(LoiQuanLy):
    def __init__(self, ma_sv: str) -> None:
        super().__init__(f"Mã sinh viên {ma_sv} đã tồn tại")
        self.ma_sv = ma_sv


def kiem_tra_diem(diem: float) -> float:
    if not 0 <= diem <= 10:
        raise DiemKhongHopLe(diem)
    return diem
for diem in (8.5, 12):
    try:
        print("Hợp lệ:", kiem_tra_diem(diem))
    except DiemKhongHopLe as loi:
        print("Lỗi:", loi, "| giá trị sai:", loi.diem)

try:
    raise TrungMaSinhVien("B24DCCN001")
except LoiQuanLy as loi:           # bắt theo lớp cha: bắt được mọi lớp con
    print(f"{type(loi).__name__}: {loi}")

kiem_tra_diem(-1)                  # không bắt: chương trình dừng
