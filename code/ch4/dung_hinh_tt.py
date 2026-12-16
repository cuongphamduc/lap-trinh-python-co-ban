import math
from abc import ABC, abstractmethod


class Hinh(ABC):
    """Giao diện chung của mọi hình phẳng."""

    @abstractmethod
    def dien_tich(self) -> float:
        """Trả về diện tích của hình."""

    @abstractmethod
    def chu_vi(self) -> float:
        """Trả về chu vi của hình."""

    def mo_ta(self) -> str:            # phương thức cụ thể, dùng chung
        return (f"{type(self).__name__}: diện tích {self.dien_tich():.2f}, "
                f"chu vi {self.chu_vi():.2f}")


class HinhTron(Hinh):
    def __init__(self, ban_kinh: float) -> None:
        self.ban_kinh = ban_kinh

    def dien_tich(self) -> float:
        return math.pi * self.ban_kinh ** 2

    def chu_vi(self) -> float:
        return 2 * math.pi * self.ban_kinh


class HinhChuNhat(Hinh):
    def __init__(self, dai: float, rong: float) -> None:
        self.dai = dai
        self.rong = rong

    def dien_tich(self) -> float:
        return self.dai * self.rong

    def chu_vi(self) -> float:
        return 2 * (self.dai + self.rong)


class HinhVuong(HinhChuNhat):          # hình vuông là một hình chữ nhật
    def __init__(self, canh: float) -> None:
        super().__init__(canh, canh)


for hinh in (HinhTron(1), HinhChuNhat(4, 3), HinhVuong(2)):
    print(hinh.mo_ta())
print(isinstance(HinhVuong(2), Hinh))
try:
    hinh = Hinh()
except TypeError as loi:
    print("TypeError:", loi)


class TamGiacDeu(Hinh):
    def __init__(self, canh: float) -> None:
        self.canh = canh

    def dien_tich(self) -> float:
        return math.sqrt(3) / 4 * self.canh ** 2
    # quên cài đặt chu_vi()


tam_giac = TamGiacDeu(2)
