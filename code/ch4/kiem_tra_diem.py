class SinhVien:
    def __init__(self, ma_sv: str, ho_ten: str) -> None:
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.diem = []

    def them_diem(self, diem: float) -> None:
        if not 0 <= diem <= 10:
            raise ValueError(f"Điểm phải nằm trong đoạn [0, 10]: {diem}")
        self.diem.append(diem)


sv = SinhVien("B24DCCN001", "Nguyễn Văn An")
sv.them_diem(8.0)
try:
    sv.them_diem(15)
except ValueError as loi:
    print("Lỗi:", loi)
print(sv.diem)
