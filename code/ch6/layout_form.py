import sys

from PyQt6.QtWidgets import (
    QApplication,
    QComboBox,
    QDoubleSpinBox,
    QFormLayout,
    QLineEdit,
    QWidget,
)

app = QApplication(sys.argv)
cua_so = QWidget()
cua_so.setWindowTitle("QFormLayout")

bieu_mau = QFormLayout(cua_so)
bieu_mau.addRow("Mã sinh viên:", QLineEdit("B24DCCN001"))
bieu_mau.addRow("Họ và tên:", QLineEdit("Nguyễn Văn An"))

o_lop = QComboBox()
o_lop.addItems(["D24CQCN01", "D24CQCN02"])
bieu_mau.addRow("Lớp:", o_lop)

o_diem = QDoubleSpinBox()
o_diem.setRange(0, 10)
o_diem.setValue(8.5)
bieu_mau.addRow("Điểm trung bình:", o_diem)

cua_so.show()
sys.exit(app.exec())
