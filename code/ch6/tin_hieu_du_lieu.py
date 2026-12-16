import sys

from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QSlider,
    QWidget,
)


class TheSinhVien(QWidget):
    """Thẻ xem trước: cập nhật ngay khi người dùng thay đổi dữ liệu."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Tín hiệu mang dữ liệu")

        self.o_ten = QLineEdit()
        self.o_lop = QComboBox()
        self.o_lop.addItems(["D24CQCN01", "D24CQCN02", "D24CQAT01"])
        self.thanh_diem = QSlider(Qt.Orientation.Horizontal)
        self.thanh_diem.setRange(0, 10)
        self.xem_truoc = QLabel()

        bo_cuc = QFormLayout(self)
        bo_cuc.addRow("Họ tên:", self.o_ten)
        bo_cuc.addRow("Lớp:", self.o_lop)
        bo_cuc.addRow("Điểm:", self.thanh_diem)
        bo_cuc.addRow("Xem trước:", self.xem_truoc)

        self.o_ten.textChanged.connect(self.khi_doi_ten)  # gửi kèm str
        self.o_lop.currentIndexChanged.connect(self.khi_doi_lop)  # int
        self.thanh_diem.valueChanged.connect(self.khi_doi_diem)  # int
        self.cap_nhat()

    def khi_doi_ten(self, noi_dung: str) -> None:
        print(f"textChanged gửi: {noi_dung!r}")
        self.cap_nhat()

    def khi_doi_lop(self, chi_so: int) -> None:
        print(f"currentIndexChanged gửi: {chi_so}")
        self.cap_nhat()

    def khi_doi_diem(self, gia_tri: int) -> None:
        print(f"valueChanged gửi: {gia_tri}")
        self.cap_nhat()

    def cap_nhat(self) -> None:
        ten = self.o_ten.text().strip() or "(chưa có tên)"
        lop = self.o_lop.currentText()
        diem = self.thanh_diem.value()
        self.xem_truoc.setText(f"<b>{ten}</b> – {lop} – {diem} điểm")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = TheSinhVien()
    cua_so.resize(380, 160)
    cua_so.show()
    sys.exit(app.exec())
