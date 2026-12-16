class TaiKhoan:
    def __init__(self, chu: str, so_du: int = 0) -> None:
        self.chu = chu                 # công khai
        self._lich_su = []             # nội bộ (quy ước)
        self.__so_du = so_du           # riêng tư (bị đổi tên)

    def nap_tien(self, so_tien: int) -> None:
        if so_tien <= 0:
            raise ValueError("Số tiền nạp phải dương")
        self.__so_du += so_tien        # trong lớp: dùng tên gốc bình thường
        self._lich_su.append(("nạp", so_tien))

    def xem_so_du(self) -> int:
        return self.__so_du


tk = TaiKhoan("Nguyễn Văn An", 500_000)
tk.nap_tien(200_000)
print(tk.chu, tk.xem_so_du())
print(tk._lich_su)                 # truy cập được, nhưng không nên
print(list(vars(tk)))              # tên thật của các thuộc tính
print(tk._TaiKhoan__so_du)         # vẫn "lách" được nếu cố tình
print(tk.__so_du)
