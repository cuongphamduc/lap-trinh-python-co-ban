import sys

from PyQt6.QtWidgets import QApplication, QHBoxLayout, QPushButton, QWidget

app = QApplication(sys.argv)
cua_so = QWidget()
cua_so.setWindowTitle("QHBoxLayout")

bo_cuc = QHBoxLayout(cua_so)  # truyền cua_so: khỏi cần gọi setLayout
bo_cuc.addWidget(QPushButton("Thêm sinh viên"))
bo_cuc.addWidget(QPushButton("Sửa thông tin"))
bo_cuc.addWidget(QPushButton("Xoá sinh viên"))

cua_so.show()
sys.exit(app.exec())
