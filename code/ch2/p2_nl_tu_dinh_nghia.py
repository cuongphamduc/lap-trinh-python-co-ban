class DiemKhongHopLe(ValueError):
    """Ngoại lệ báo điểm nằm ngoài thang điểm."""


def kiem_tra_diem(diem: float) -> None:
    if not 0 <= diem <= 10:
        raise DiemKhongHopLe(f"Điểm {diem} nằm ngoài thang 10")


try:
    kiem_tra_diem(11)
except DiemKhongHopLe as loi:
    print("Lỗi:", loi)
