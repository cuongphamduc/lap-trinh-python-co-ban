import sys

from PyQt6.QtWidgets import (
    QApplication,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class BoDem(QWidget):
    """Đếm số lần người dùng bấm nút."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Bộ đếm")
        self.so_lan = 0

        self.nhan = QLabel("Bạn chưa bấm lần nào")
        self.nut_bam = QPushButton("Bấm vào đây")
        self.nut_xoa = QPushButton("Đặt lại")

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addWidget(self.nhan)
        bo_cuc.addWidget(self.nut_bam)
        bo_cuc.addWidget(self.nut_xoa)

        # Nối tín hiệu với hàm xử lý
        self.nut_bam.clicked.connect(self.tang)
        self.nut_xoa.clicked.connect(self.dat_lai)

    def tang(self) -> None:
        self.so_lan += 1
        self.nhan.setText(f"Bạn đã bấm {self.so_lan} lần")

    def dat_lai(self) -> None:
        self.so_lan = 0
        self.nhan.setText("Bạn chưa bấm lần nào")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = BoDem()
    cua_so.resize(300, 140)
    cua_so.show()
    sys.exit(app.exec())
