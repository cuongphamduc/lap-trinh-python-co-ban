class SoDuKhongDu(Exception):
    def __init__(self, con_thieu: int) -> None:
        super().__init__(f"Số dư không đủ, còn thiếu {con_thieu:,} đồng")
        self.con_thieu = con_thieu


class TaiKhoan:
    def __init__(self, chu: str, so_du: int = 0) -> None:
        self.chu = chu
        self._so_du = so_du

    @property
    def so_du(self) -> int:            # chỉ đọc
        return self._so_du

    def nap(self, so_tien: int) -> None:
        if so_tien <= 0:
            raise ValueError("Số tiền nạp phải dương")
        self._so_du += so_tien

    def rut(self, so_tien: int) -> None:
        if so_tien <= 0:
            raise ValueError("Số tiền rút phải dương")
        if so_tien > self._so_du:
            raise SoDuKhongDu(so_tien - self._so_du)
        self._so_du -= so_tien


tk = TaiKhoan("Nguyễn Văn An", 500_000)
tk.nap(200_000)
try:
    tk.rut(1_000_000)
except SoDuKhongDu as loi:
    print(loi, "|", loi.con_thieu)
tk.rut(300_000)
print(tk.so_du)
