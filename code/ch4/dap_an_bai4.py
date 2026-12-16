class ThoiGian:
    def __init__(self, gio: int = 0, phut: int = 0, giay: int = 0) -> None:
        tong = gio * 3600 + phut * 60 + giay
        self.gio, con_lai = divmod(tong, 3600)     # tự xử lý nhớ
        self.phut, self.giay = divmod(con_lai, 60)

    def tong_giay(self) -> int:
        return self.gio * 3600 + self.phut * 60 + self.giay

    def __str__(self) -> str:
        return f"{self.gio:02}:{self.phut:02}:{self.giay:02}"

    __repr__ = __str__

    def __eq__(self, khac: object) -> bool:
        if not isinstance(khac, ThoiGian):
            return NotImplemented
        return self.tong_giay() == khac.tong_giay()

    def __lt__(self, khac: ThoiGian) -> bool:
        return self.tong_giay() < khac.tong_giay()

    def __add__(self, khac: ThoiGian) -> ThoiGian:
        return ThoiGian(giay=self.tong_giay() + khac.tong_giay())


a = ThoiGian(1, 45, 50)
b = ThoiGian(0, 30, 15)
print(a + b, a == ThoiGian(0, 105, 50), b < a)
print(sorted([a, b, ThoiGian(1, 0, 0)]))
