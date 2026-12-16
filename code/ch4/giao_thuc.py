from typing import Protocol


class CoDienTich(Protocol):
    def dien_tich(self) -> float: ...


class ManhDat:                         # không kế thừa CoDienTich
    def __init__(self, met_vuong: float) -> None:
        self.met_vuong = met_vuong

    def dien_tich(self) -> float:
        return self.met_vuong


def tong_dien_tich(cac_hinh: list[CoDienTich]) -> float:
    return sum(hinh.dien_tich() for hinh in cac_hinh)


print(tong_dien_tich([ManhDat(120.5), ManhDat(80)]))
