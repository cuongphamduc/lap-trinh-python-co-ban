import sys

from PyQt6.QtWidgets import (
    QApplication,
    QGridLayout,
    QLineEdit,
    QPushButton,
    QWidget,
)

app = QApplication(sys.argv)
cua_so = QWidget()
cua_so.setWindowTitle("QGridLayout")

luoi = QGridLayout(cua_so)
man_hinh = QLineEdit("0")
man_hinh.setReadOnly(True)
luoi.addWidget(
    man_hinh, 0, 0, 1, 4
)  # hàng 0, cột 0, cao 1 hàng, rộng 4 cột

phim = ["7", "8", "9", "/", "4", "5", "6", "*", "1", "2", "3", "-"]
for vi_tri, ky_tu in enumerate(phim):
    hang, cot = divmod(vi_tri, 4)
    luoi.addWidget(QPushButton(ky_tu), hang + 1, cot)

luoi.addWidget(QPushButton("0"), 4, 0, 1, 2)  # phím 0 rộng 2 cột
luoi.addWidget(QPushButton("="), 4, 2)
luoi.addWidget(QPushButton("+"), 4, 3)

cua_so.show()
sys.exit(app.exec())
