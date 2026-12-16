"""Xác định vị trí tệp kèm theo ứng dụng và thư mục dữ liệu người dùng."""

import sys
from pathlib import Path


def duong_dan_tai_nguyen(duong_dan_tuong_doi: str) -> Path:
    """Đường dẫn tới tệp chỉ đọc đi kèm ứng dụng (ví dụ dữ liệu mẫu)."""
    if getattr(sys, "frozen", False):  # đang chạy từ bản PyInstaller
        goc = Path(sys._MEIPASS)
    else:  # đang chạy từ mã nguồn: thư mục gốc của dự án
        goc = Path(__file__).resolve().parent.parent
    return goc / duong_dan_tuong_doi


def tep_csdl_mac_dinh() -> Path:
    """Tệp cơ sở dữ liệu trong thư mục nhà của người dùng (ghi được)."""
    thu_muc = Path.home() / ".quan_ly_sinh_vien"
    thu_muc.mkdir(exist_ok=True)
    return thu_muc / "sinh_vien.db"
