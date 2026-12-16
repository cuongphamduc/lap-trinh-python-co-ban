import sys
from pathlib import Path

from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QWidget

TEP_UI = Path(__file__).parent / "form_sinh_vien.ui"


class FormSinhVien(QWidget):
    """Giao diện lấy từ tệp .ui, phần xử lý viết bằng Python."""

    def __init__(self) -> None:
        super().__init__()
        uic.loadUi(TEP_UI, self)  # tạo các widget theo mô tả trong tệp
        self.cac_diem: list[float] = []
        self.nut_them.clicked.connect(self.them)

    def them(self) -> None:
        ho_ten = self.o_ho_ten.text().strip()
        if not ho_ten:
            return
        diem = self.o_diem.value()
        self.cac_diem.append(diem)
        self.danh_sach.addItem(f"{ho_ten}: {diem:.2f}")
        si_so = len(self.cac_diem)
        trung_binh = sum(self.cac_diem) / si_so
        self.nhan_tong_ket.setText(
            f"{si_so} sinh viên, điểm trung bình {trung_binh:.2f}"
        )
        self.o_ho_ten.clear()
        self.o_ho_ten.setFocus()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = FormSinhVien()
    cua_so.show()
    sys.exit(app.exec())
