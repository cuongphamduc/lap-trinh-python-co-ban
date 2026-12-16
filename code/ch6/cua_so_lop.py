import sys

from PyQt6.QtWidgets import QApplication, QLabel, QVBoxLayout, QWidget


class CuaSoChao(QWidget):
    """Cửa sổ hiển thị một lời chào."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Xin chào PyQt6")
        self.resize(360, 160)

        self.nhan = QLabel("Chào mừng bạn đến với lập trình giao diện!")
        bo_cuc = QVBoxLayout(self)
        bo_cuc.addWidget(self.nhan)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = CuaSoChao()
    cua_so.show()
    sys.exit(app.exec())
