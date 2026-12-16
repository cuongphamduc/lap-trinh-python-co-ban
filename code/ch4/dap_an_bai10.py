from abc import ABC, abstractmethod


class PhuongTien(ABC):
    def __init__(self, bien_so: str) -> None:
        self.bien_so = bien_so

    @abstractmethod
    def phi_gui_xe(self, so_gio: int) -> int:
        """Trả về phí gửi xe (đồng) cho so_gio giờ."""

    def mo_ta(self) -> str:
        return f"{type(self).__name__} {self.bien_so}"


class XeDap(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 2_000                           # đồng giá mỗi lượt


class XeMay(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 5_000 if so_gio <= 4 else 10_000


class OTo(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 25_000 * so_gio                 # tính theo giờ


def doanh_thu(luot_gui: list[tuple[PhuongTien, int]]) -> int:
    return sum(xe.phi_gui_xe(so_gio) for xe, so_gio in luot_gui)


luot_gui = [(XeDap("không biển"), 3), (XeMay("29X1-123.45"), 6),
            (OTo("30A-678.90"), 2)]
for xe, so_gio in luot_gui:
    print(f"{xe.mo_ta():22} {so_gio} giờ: {xe.phi_gui_xe(so_gio):>7,} đồng")
print(f"Doanh thu: {doanh_thu(luot_gui):,} đồng")
