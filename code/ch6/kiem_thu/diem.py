"""Các hàm xử lý điểm – đối tượng để kiểm thử trong mục 6.2.2."""

import json
from pathlib import Path


def diem_trung_binh(ds_diem: list[float]) -> float:
    """Trả về trung bình cộng của danh sách điểm."""
    if not ds_diem:
        raise ValueError("Danh sách điểm rỗng")
    return sum(ds_diem) / len(ds_diem)


def xep_loai(diem: float) -> str:
    """Xếp loại học lực theo thang điểm 10."""
    if not 0 <= diem <= 10:
        raise ValueError(f"Điểm không hợp lệ: {diem}")
    if diem >= 8:
        return "Giỏi"
    if diem >= 6.5:
        return "Khá"
    if diem >= 5:
        return "Trung bình"
    return "Yếu"


def luu_bang_diem(bang_diem: dict[str, float], duong_dan: Path) -> None:
    """Ghi bảng điểm {mã SV: điểm} ra tệp JSON."""
    noi_dung = json.dumps(bang_diem, ensure_ascii=False, indent=2)
    duong_dan.write_text(noi_dung, encoding="utf-8")


def doc_bang_diem(duong_dan: Path) -> dict[str, float]:
    """Đọc bảng điểm từ tệp JSON; tệp chưa tồn tại thì trả về dict rỗng."""
    if not duong_dan.exists():
        return {}
    return json.loads(duong_dan.read_text(encoding="utf-8"))
