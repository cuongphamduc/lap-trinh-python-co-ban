"""Tìm tệp dữ liệu kèm theo, dù chạy từ mã nguồn hay từ bản đóng gói."""

import sys
from pathlib import Path


def duong_dan_tai_nguyen(duong_dan_tuong_doi: str) -> Path:
    """Trả về đường dẫn tuyệt đối tới một tệp dữ liệu của ứng dụng."""
    if getattr(sys, "frozen", False):
        # Chạy từ bản đóng gói: PyInstaller ghi thư mục gốc vào _MEIPASS
        goc = Path(sys._MEIPASS)
    else:
        # Đang chạy từ mã nguồn: lấy thư mục chứa tệp .py này
        goc = Path(__file__).resolve().parent
    return goc / duong_dan_tuong_doi
