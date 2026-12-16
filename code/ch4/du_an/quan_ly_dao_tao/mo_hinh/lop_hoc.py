"""Lớp LopHoc: quản lý danh sách sinh viên."""

from ..ngoai_le import TrungMaSinhVien
from .sinh_vien import SinhVien


class LopHoc:
    def __init__(self, ten_lop: str) -> None:
        self.ten_lop = ten_lop
        self._ds_sv: dict[str, SinhVien] = {}      # khoá là mã sinh viên

    def them(self, sv: SinhVien) -> None:
        if sv.ma_sv in self._ds_sv:
            raise TrungMaSinhVien(sv.ma_sv)
        self._ds_sv[sv.ma_sv] = sv

    def tim(self, ma_sv: str) -> SinhVien | None:
        return self._ds_sv.get(ma_sv)

    def xep_hang(self) -> list[SinhVien]:
        return sorted(self, key=lambda sv: sv.diem_tb, reverse=True)

    def __len__(self) -> int:
        return len(self._ds_sv)

    def __iter__(self):
        return iter(self._ds_sv.values())

    def __contains__(self, ma_sv: str) -> bool:
        return ma_sv in self._ds_sv
