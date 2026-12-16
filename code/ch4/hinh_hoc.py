import math


class HinhTron:
    def __init__(self, ban_kinh: float) -> None:
        self.ban_kinh = ban_kinh

    def dien_tich(self) -> float:
        return math.pi * self.ban_kinh ** 2

    def __repr__(self) -> str:
        return f"HinhTron({self.ban_kinh})"


class HinhChuNhat:
    def __init__(self, dai: float, rong: float) -> None:
        self.dai = dai
        self.rong = rong

    def dien_tich(self) -> float:
        return self.dai * self.rong

    def __repr__(self) -> str:
        return f"HinhChuNhat({self.dai}, {self.rong})"


class TamGiacVuong:
    def __init__(self, canh_a: float, canh_b: float) -> None:
        self.canh_a = canh_a
        self.canh_b = canh_b

    def dien_tich(self) -> float:
        return self.canh_a * self.canh_b / 2

    def __repr__(self) -> str:
        return f"TamGiacVuong({self.canh_a}, {self.canh_b})"


def tong_dien_tich(cac_hinh) -> float:
    return sum(hinh.dien_tich() for hinh in cac_hinh)
