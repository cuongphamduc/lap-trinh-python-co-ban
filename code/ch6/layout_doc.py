import sys

from PyQt6.QtWidgets import QApplication, QPushButton, QVBoxLayout, QWidget

app = QApplication(sys.argv)
cua_so = QWidget()
cua_so.setWindowTitle("QVBoxLayout")

bo_cuc = QVBoxLayout()
bo_cuc.addWidget(QPushButton("Thêm sinh viên"))
bo_cuc.addWidget(QPushButton("Sửa thông tin"))
bo_cuc.addWidget(QPushButton("Xoá sinh viên"))
cua_so.setLayout(bo_cuc)

cua_so.show()
sys.exit(app.exec())
