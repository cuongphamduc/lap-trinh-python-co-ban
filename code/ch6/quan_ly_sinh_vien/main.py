"""Điểm vào của ứng dụng Quản lý sinh viên."""

import argparse
import sys

from PyQt6.QtWidgets import QApplication

from qlsv.giao_dien import CuaSoChinh
from qlsv.kho_du_lieu import KhoSinhVien
from qlsv.tai_nguyen import tep_csdl_mac_dinh


def doc_tham_so() -> argparse.Namespace:
    mo_ta = "Ứng dụng quản lý sinh viên"
    bo_doc = argparse.ArgumentParser(description=mo_ta)
    bo_doc.add_argument("--csdl", help="đường dẫn tệp cơ sở dữ liệu SQLite")
    bo_doc.add_argument(
        "--kiem-tra",
        action="store_true",
        help="khởi động thử rồi thoát ngay (dùng sau khi đóng gói)",
    )
    return bo_doc.parse_args()


def main() -> int:
    tham_so = doc_tham_so()
    app = QApplication(sys.argv)
    kho = KhoSinhVien(tham_so.csdl or tep_csdl_mac_dinh())
    cua_so = CuaSoChinh(kho)
    if tham_so.kiem_tra:
        print(f"Khởi động thành công, kho có {kho.dem()} sinh viên")
        return 0
    cua_so.show()
    ma_thoat = app.exec()
    kho.dong()
    return ma_thoat


if __name__ == "__main__":
    sys.exit(main())
