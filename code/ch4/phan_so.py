from math import gcd


class PhanSo:
    """Phân số tu/mau, luôn được lưu ở dạng tối giản."""

    def __init__(self, tu: int, mau: int = 1) -> None:
        if mau == 0:
            raise ZeroDivisionError("Mẫu số phải khác 0")
        if mau < 0:                    # đưa dấu âm lên tử số
            tu, mau = -tu, -mau
        uoc = gcd(tu, mau)
        self.tu = tu // uoc
        self.mau = mau // uoc

    def __repr__(self) -> str:
        return f"PhanSo({self.tu}, {self.mau})"

    def __str__(self) -> str:
        return f"{self.tu}/{self.mau}" if self.mau != 1 else f"{self.tu}"

    def __add__(self, khac: PhanSo) -> PhanSo:
        return PhanSo(self.tu * khac.mau + khac.tu * self.mau,
                      self.mau * khac.mau)

    def __mul__(self, khac: PhanSo) -> PhanSo:
        return PhanSo(self.tu * khac.tu, self.mau * khac.mau)

    def __eq__(self, khac: object) -> bool:
        if not isinstance(khac, PhanSo):
            return NotImplemented
        return self.tu == khac.tu and self.mau == khac.mau

    def __lt__(self, khac: PhanSo) -> bool:
        return self.tu * khac.mau < khac.tu * self.mau
