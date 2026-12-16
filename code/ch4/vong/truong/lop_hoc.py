from .sinh_vien import SinhVien        # ...và lop_hoc lại cần sinh_vien


class LopHoc:
    def __init__(self, ten_lop: str) -> None:
        self.ten_lop = ten_lop
        self.ds_sv: list[SinhVien] = []
