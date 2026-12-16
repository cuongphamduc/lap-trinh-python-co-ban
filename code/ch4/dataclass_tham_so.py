from dataclasses import FrozenInstanceError, dataclass


@dataclass(order=True)
class KetQua:
    diem: float                    # trường so sánh trước tiên
    ho_ten: str


@dataclass(frozen=True)
class MonHoc:
    ma_mon: str
    ten_mon: str
    so_tin_chi: int = 3


bang = [KetQua(8.5, "An"), KetQua(9.0, "Dũng"), KetQua(8.5, "Bình")]
print(sorted(bang, reverse=True))

python = MonHoc("INT1340", "Lập trình Python")
print(python)
try:
    python.so_tin_chi = 4
except FrozenInstanceError as loi:
    print("Lỗi:", loi)

diem_theo_mon = {python: 8.5}      # đối tượng frozen làm khoá từ điển
print(diem_theo_mon[MonHoc("INT1340", "Lập trình Python")])
