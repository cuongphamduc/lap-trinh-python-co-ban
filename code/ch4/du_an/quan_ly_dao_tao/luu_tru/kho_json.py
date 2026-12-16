"""Lưu và nạp lớp học với tệp JSON."""

import json
from pathlib import Path

from ..mo_hinh import LopHoc, SinhVien


def luu_lop(lop: LopHoc, tep: str | Path) -> None:
    du_lieu = {"ten_lop": lop.ten_lop,
               "sinh_vien": [sv.thanh_dict() for sv in lop]}
    Path(tep).write_text(
        json.dumps(du_lieu, ensure_ascii=False, indent=2), encoding="utf-8")


def nap_lop(tep: str | Path) -> LopHoc:
    du_lieu = json.loads(Path(tep).read_text(encoding="utf-8"))
    lop = LopHoc(du_lieu["ten_lop"])
    for d in du_lieu["sinh_vien"]:
        lop.them(SinhVien.tu_dict(d))
    return lop
