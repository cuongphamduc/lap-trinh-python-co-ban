class SinhVien:
    def __init__(self, ma_sv: str, ho_ten: str, diem_tb: float) -> None:
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.diem_tb = diem_tb

    def __str__(self) -> str:
        return f"{self.ho_ten} ({self.ma_sv}) - ĐTB {self.diem_tb:.2f}"

    def __repr__(self) -> str:
        return (f"SinhVien({self.ma_sv!r}, {self.ho_ten!r}, "
                f"{self.diem_tb!r})")

    def __eq__(self, khac: object) -> bool:
        if not isinstance(khac, SinhVien):
            return NotImplemented
        return self.ma_sv == khac.ma_sv

    def __lt__(self, khac: SinhVien) -> bool:
        return self.diem_tb < khac.diem_tb
