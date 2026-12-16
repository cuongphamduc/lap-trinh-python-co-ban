"""Chọn module định dạng theo TÊN lúc chạy – PyInstaller không thấy được."""

import importlib
import sys

DIEM = {"Nguyễn Văn An": 8.5, "Trần Thị Bình": 7.0}

kieu = sys.argv[1] if len(sys.argv) > 1 else "van_ban"
module = importlib.import_module(f"kieu_{kieu}")
print(module.dinh_dang(DIEM))
