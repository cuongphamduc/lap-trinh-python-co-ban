import sys

from PyQt6.QtCore import QDate, Qt
from PyQt6.QtWidgets import (
    QApplication,
    QCheckBox,
    QComboBox,
    QDateEdit,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QLineEdit,
    QProgressBar,
    QPushButton,
    QRadioButton,
    QSlider,
    QSpinBox,
    QWidget,
)


class BoSuuTapWidget(QWidget):
    """Trưng bày các widget nhập liệu thông dụng."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Các widget thông dụng")
        bo_cuc = QFormLayout(self)

        bo_cuc.addRow("QLabel:", QLabel("Dòng chữ <b>chỉ để đọc</b>"))

        o_nhap = QLineEdit()
        o_nhap.setPlaceholderText("Nhập họ tên...")
        bo_cuc.addRow("QLineEdit:", o_nhap)

        hop_chon = QComboBox()
        hop_chon.addItems(["D24CQCN01", "D24CQCN02", "D24CQAT01"])
        bo_cuc.addRow("QComboBox:", hop_chon)

        o_so = QSpinBox()
        o_so.setRange(1, 150)
        o_so.setValue(18)
        bo_cuc.addRow("QSpinBox:", o_so)

        o_so_thuc = QDoubleSpinBox()
        o_so_thuc.setRange(0, 10)
        o_so_thuc.setSingleStep(0.25)
        o_so_thuc.setValue(7.5)
        bo_cuc.addRow("QDoubleSpinBox:", o_so_thuc)

        o_danh_dau = QCheckBox("Đã đóng học phí")
        o_danh_dau.setChecked(True)
        bo_cuc.addRow("QCheckBox:", o_danh_dau)

        nut_chon = QRadioButton("Hệ chính quy")
        nut_chon.setChecked(True)
        bo_cuc.addRow("QRadioButton:", nut_chon)

        thanh_truot = QSlider(Qt.Orientation.Horizontal)
        thanh_truot.setRange(0, 100)
        thanh_truot.setValue(40)
        bo_cuc.addRow("QSlider:", thanh_truot)

        tien_do = QProgressBar()
        tien_do.setValue(65)
        bo_cuc.addRow("QProgressBar:", tien_do)

        o_ngay = QDateEdit(QDate(2006, 9, 2))
        o_ngay.setDisplayFormat("dd/MM/yyyy")
        bo_cuc.addRow("QDateEdit:", o_ngay)
        bo_cuc.addRow("QPushButton:", QPushButton("Lưu thông tin"))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = BoSuuTapWidget()
    cua_so.show()
    sys.exit(app.exec())
