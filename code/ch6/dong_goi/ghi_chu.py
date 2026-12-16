import sys
from pathlib import Path

from PyQt6.QtGui import QAction, QKeySequence
from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QMainWindow,
    QMessageBox,
    QTextEdit,
)

BO_LOC = "Tệp văn bản (*.txt);;Mọi tệp (*)"


class GhiChu(QMainWindow):
    """Trình soạn ghi chú tối giản: mới, mở, lưu tệp văn bản."""

    def __init__(self) -> None:
        super().__init__()
        self.duong_dan: Path | None = None
        self.soan_thao = QTextEdit()
        self.setCentralWidget(self.soan_thao)
        self.tao_menu()
        self.soan_thao.textChanged.connect(self.cap_nhat_trang_thai)
        self.cap_nhat_tieu_de()
        self.cap_nhat_trang_thai()

    def tao_menu(self) -> None:
        menu_tep = self.menuBar().addMenu("&Tệp")
        cac_muc = [
            ("&Mới", QKeySequence.StandardKey.New, self.tao_moi),
            ("M&ở...", QKeySequence.StandardKey.Open, self.mo_tep),
            ("&Lưu", QKeySequence.StandardKey.Save, self.luu_tep),
        ]
        for ten, phim_tat, ham_xu_ly in cac_muc:
            hanh_dong = QAction(ten, self)
            hanh_dong.setShortcut(phim_tat)
            hanh_dong.triggered.connect(ham_xu_ly)
            menu_tep.addAction(hanh_dong)
        menu_tep.addSeparator()
        hd_thoat = QAction("T&hoát", self)
        hd_thoat.setShortcut("Ctrl+Q")
        hd_thoat.triggered.connect(self.close)
        menu_tep.addAction(hd_thoat)

        menu_tro_giup = self.menuBar().addMenu("Trợ &giúp")
        hd_gioi_thieu = QAction("&Giới thiệu", self)
        hd_gioi_thieu.triggered.connect(
            lambda: QMessageBox.about(
                self, "Giới thiệu", "Ghi chú 1.0 – ví dụ của chương 6"
            )
        )
        menu_tro_giup.addAction(hd_gioi_thieu)

    # ----- các hàm xử lý -----
    def tao_moi(self) -> None:
        self.soan_thao.clear()
        self.duong_dan = None
        self.cap_nhat_tieu_de()

    def mo_tep(self) -> None:
        ten, _ = QFileDialog.getOpenFileName(self, "Mở ghi chú", "", BO_LOC)
        if not ten:
            return
        try:
            noi_dung = Path(ten).read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as loi:
            QMessageBox.critical(self, "Không mở được tệp", str(loi))
            return
        self.soan_thao.setPlainText(noi_dung)
        self.duong_dan = Path(ten)
        self.cap_nhat_tieu_de()

    def luu_tep(self) -> None:
        if self.duong_dan is None:
            ten, _ = QFileDialog.getSaveFileName(
                self, "Lưu ghi chú", "ghi_chu.txt", BO_LOC
            )
            if not ten:
                return
            self.duong_dan = Path(ten)
        noi_dung = self.soan_thao.toPlainText()
        self.duong_dan.write_text(noi_dung, encoding="utf-8")
        self.cap_nhat_tieu_de()
        self.statusBar().showMessage(f"Đã lưu {self.duong_dan.name}", 3000)

    def cap_nhat_tieu_de(self) -> None:
        ten = self.duong_dan.name if self.duong_dan else "Chưa đặt tên"
        self.setWindowTitle(f"{ten} – Ghi chú")

    def cap_nhat_trang_thai(self) -> None:
        noi_dung = self.soan_thao.toPlainText()
        so_dong = noi_dung.count("\n") + 1
        self.statusBar().showMessage(
            f"{so_dong} dòng, {len(noi_dung.split())} từ, "
            f"{len(noi_dung)} ký tự"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = GhiChu()
    cua_so.resize(520, 320)
    cua_so.show()
    sys.exit(app.exec())
