import sys

from PyQt6.QtWidgets import QApplication, QPushButton


def chao() -> None:
    print("Xin chào!")


app = QApplication(sys.argv)
nut = QPushButton("Chào")
nut.clicked.connect(chao())  # SAI: có cặp ngoặc nên hàm bị gọi ngay
