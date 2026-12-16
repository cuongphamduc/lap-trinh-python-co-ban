from nhan_su import Nguoi


class SinhVien(Nguoi):
    def __init__(self, ho_ten: str, nam_sinh: int, ma_sv: str) -> None:
        self.ma_sv = ma_sv             # quên super().__init__(...)


an = SinhVien("Nguyễn Văn An", 2006, "B24DCCN001")
print(an.ma_sv)
print(an.gioi_thieu())
