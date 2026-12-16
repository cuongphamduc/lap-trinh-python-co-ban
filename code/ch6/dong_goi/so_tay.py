import sys

from PyQt6.QtGui import QAction, QIcon
from PyQt6.QtWidgets import QApplication, QMessageBox

from ghi_chu import GhiChu
from tai_nguyen import duong_dan_tai_nguyen


class SoTay(GhiChu):
    """Ứng dụng ghi chú có thêm biểu tượng và tệp hướng dẫn kèm theo."""

    def __init__(self) -> None:
        super().__init__()
        tep_anh = duong_dan_tai_nguyen("tai_nguyen/bieu_tuong.png")
        self.setWindowIcon(QIcon(str(tep_anh)))

        tep_huong_dan = duong_dan_tai_nguyen("tai_nguyen/huong_dan.txt")
        self.huong_dan = tep_huong_dan.read_text(encoding="utf-8")
        self.soan_thao.setPlaceholderText(self.huong_dan)

        hd_huong_dan = QAction("&Hướng dẫn", self)
        hd_huong_dan.setShortcut("F1")
        hd_huong_dan.triggered.connect(self.xem_huong_dan)
        self.menuBar().addAction(hd_huong_dan)

    def xem_huong_dan(self) -> None:
        QMessageBox.information(self, "Hướng dẫn", self.huong_dan)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = SoTay()
    if "--kiem-tra" in sys.argv:  # chạy thử không cần người dùng
        print("Khởi động thành công:", cua_so.windowTitle())
        sys.exit(0)
    cua_so.resize(520, 320)
    cua_so.show()
    sys.exit(app.exec())
