"""Lớp LopHoc: quản lý danh sách sinh viên của một lớp."""

import json
from pathlib import Path

from sinh_vien import SinhVien


class LopHoc:
    """Một lớp học chứa nhiều sinh viên."""

    def __init__(self, ten_lop: str) -> None:
        self.ten_lop = ten_lop
        self.ds_sv: list[SinhVien] = []

    def tim(self, ma_sv: str) -> SinhVien | None:
        """Trả về sinh viên có mã ma_sv, hoặc None nếu không có."""
        for sv in self.ds_sv:
            if sv.ma_sv == ma_sv:
                return sv
        return None

    def them(self, sv: SinhVien) -> None:
        if self.tim(sv.ma_sv) is not None:
            raise ValueError(f"Trùng mã sinh viên: {sv.ma_sv}")
        self.ds_sv.append(sv)

    def xoa(self, ma_sv: str) -> bool:
        """Xoá sinh viên theo mã; trả về True nếu xoá được."""
        sv = self.tim(ma_sv)
        if sv is None:
            return False
        self.ds_sv.remove(sv)
        return True

    def xep_hang(self) -> list[SinhVien]:
        """Danh sách sinh viên theo điểm trung bình giảm dần."""
        return sorted(self.ds_sv, key=lambda sv: sv.diem_tb(),
                      reverse=True)

    def thong_ke(self) -> dict[str, int]:
        """Đếm số sinh viên theo từng mức xếp loại."""
        dem: dict[str, int] = {}
        for sv in self.ds_sv:
            loai = sv.xep_loai()
            dem[loai] = dem.get(loai, 0) + 1
        return dem

    # --- Bổ sung vào lớp LopHoc: lưu và nạp tệp JSON ---

    def luu(self, tep: str | Path) -> None:
        """Ghi lớp học ra tệp JSON."""
        du_lieu = {
            "ten_lop": self.ten_lop,
            "sinh_vien": [sv.thanh_dict() for sv in self.ds_sv],
        }
        noi_dung = json.dumps(du_lieu, ensure_ascii=False, indent=2)
        Path(tep).write_text(noi_dung, encoding="utf-8")

    @classmethod
    def nap(cls, tep: str | Path) -> LopHoc:
        """Hàm tạo thay thế: đọc lớp học từ tệp JSON."""
        du_lieu = json.loads(Path(tep).read_text(encoding="utf-8"))
        lop = cls(du_lieu["ten_lop"])
        for d in du_lieu["sinh_vien"]:
            lop.them(SinhVien.tu_dict(d))
        return lop

    # --- Bổ sung vào lớp LopHoc: các phương thức đặc biệt ---

    def __len__(self) -> int:                      # len(lop)
        return len(self.ds_sv)

    def __contains__(self, ma_sv: str) -> bool:    # ma_sv in lop
        return self.tim(ma_sv) is not None

    def __getitem__(self, vi_tri: int) -> SinhVien:    # lop[vi_tri]
        return self.ds_sv[vi_tri]

    def __iter__(self):                            # for sv in lop
        return iter(self.ds_sv)

    def __repr__(self) -> str:
        return f"LopHoc({self.ten_lop!r}, {len(self)} sinh viên)"
