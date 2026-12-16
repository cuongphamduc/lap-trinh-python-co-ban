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


cac_hinh = [HinhTron(1), HinhChuNhat(4, 3), TamGiacVuong(3, 4)]
for hinh in cac_hinh:
    print(f"{hinh!r:20} diện tích = {hinh.dien_tich():6.2f}")
print(f"Tổng diện tích: {tong_dien_tich(cac_hinh):.2f}")


class ManhDat:
    """Không liên quan gì đến các lớp hình, nhưng cũng có dien_tich()."""

    def __init__(self, chu_dat: str, met_vuong: float) -> None:
        self.chu_dat = chu_dat
        self.met_vuong = met_vuong

    def dien_tich(self) -> float:
        return self.met_vuong


print(tong_dien_tich([HinhChuNhat(4, 3), ManhDat("Ông Tư", 120.5)]))
print(tong_dien_tich([HinhChuNhat(4, 3), "hình vuông cạnh 2"]))
