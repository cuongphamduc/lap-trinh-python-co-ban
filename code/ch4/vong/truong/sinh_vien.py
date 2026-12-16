from .lop_hoc import LopHoc            # sinh_vien cần lop_hoc...


class SinhVien:
    def __init__(self, ho_ten: str, lop: LopHoc) -> None:
        self.ho_ten = ho_ten
        self.lop = lop
