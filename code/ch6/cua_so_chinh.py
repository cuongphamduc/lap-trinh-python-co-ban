import sys

from PyQt6.QtGui import QAction
from PyQt6.QtWidgets import QApplication, QMainWindow, QTextEdit


class CuaSoChinh(QMainWindow):
    """Cửa sổ chính có đủ thanh menu, thanh công cụ, thanh trạng thái."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Sổ tay sinh viên")
        self.resize(520, 300)

        # 1. Vùng trung tâm: nơi đặt nội dung chính
        self.soan_thao = QTextEdit()
        self.soan_thao.setPlainText("Vùng trung tâm (central widget)")
        self.setCentralWidget(self.soan_thao)

        # 2. Các hành động dùng chung cho menu và thanh công cụ
        hd_moi = QAction("Mới", self)
        hd_mo = QAction("Mở...", self)
        hd_luu = QAction("Lưu", self)
        hd_thoat = QAction("Thoát", self)
        hd_thoat.triggered.connect(self.close)

        # 3. Thanh menu
        menu_tep = self.menuBar().addMenu("Tệp")
        menu_tep.addAction(hd_moi)
        menu_tep.addAction(hd_mo)
        menu_tep.addAction(hd_luu)
        menu_tep.addSeparator()
        menu_tep.addAction(hd_thoat)
        self.menuBar().addMenu("Soạn thảo")
        self.menuBar().addMenu("Trợ giúp")

        # 4. Thanh công cụ
        thanh_cong_cu = self.addToolBar("Chính")
        thanh_cong_cu.addAction(hd_moi)
        thanh_cong_cu.addAction(hd_mo)
        thanh_cong_cu.addAction(hd_luu)

        # 5. Thanh trạng thái
        self.statusBar().showMessage("Sẵn sàng")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = CuaSoChinh()
    cua_so.show()
    sys.exit(app.exec())
