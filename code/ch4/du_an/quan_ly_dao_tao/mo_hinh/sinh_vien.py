"""Lớp SinhVien."""

from quan_ly_dao_tao.ngoai_le import DiemKhongHopLe    # import tuyệt đối

from .nguoi import Nguoi                               # import tương đối


class SinhVien(Nguoi):
    def __init__(self, ma_sv: str, ho_ten: str, nam_sinh: int,
                 diem: list[float] | None = None) -> None:
        super().__init__(ho_ten, nam_sinh)
        self._ma_sv = ma_sv
        self._diem: list[float] = []
        for d in diem or []:
            self.them_diem(d)

    @property
    def ma_sv(self) -> str:
        return self._ma_sv

    @property
    def diem(self) -> tuple[float, ...]:
        return tuple(self._diem)

    @property
    def diem_tb(self) -> float:
        return sum(self._diem) / len(self._diem) if self._diem else 0.0

    def them_diem(self, diem: float) -> None:
        if not 0 <= diem <= 10:
            raise DiemKhongHopLe(diem)
        self._diem.append(diem)

    def xep_loai(self) -> str:
        cac_muc = ((9.0, "Xuất sắc"), (8.0, "Giỏi"), (7.0, "Khá"),
                   (5.0, "Trung bình"), (4.0, "Yếu"))
        for nguong, loai in cac_muc:
            if self.diem_tb >= nguong:
                return loai
        return "Kém"

    def thanh_dict(self) -> dict:
        return {"ma_sv": self.ma_sv, "ho_ten": self.ho_ten,
                "nam_sinh": self.nam_sinh, "diem": list(self.diem)}

    @classmethod
    def tu_dict(cls, d: dict) -> SinhVien:
        return cls(d["ma_sv"], d["ho_ten"], d["nam_sinh"], d.get("diem"))

    def __eq__(self, khac: object) -> bool:
        if not isinstance(khac, SinhVien):
            return NotImplemented
        return self.ma_sv == khac.ma_sv

    def __hash__(self) -> int:
        return hash(self.ma_sv)
