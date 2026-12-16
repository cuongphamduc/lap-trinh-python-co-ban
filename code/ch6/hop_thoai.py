import sys

from PyQt6.QtWidgets import (
    QApplication,
    QFileDialog,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class CuaSoHopThoai(QWidget):
    """Thử các hộp thoại dựng sẵn của Qt."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Hộp thoại")
        self.nhan = QLabel("Chưa chọn tệp nào")
        nut_thong_bao = QPushButton("Thông báo")
        nut_hoi = QPushButton("Hỏi xác nhận")
        nut_tep = QPushButton("Chọn tệp...")

        bo_cuc = QVBoxLayout(self)
        for w in (self.nhan, nut_thong_bao, nut_hoi, nut_tep):
            bo_cuc.addWidget(w)

        nut_thong_bao.clicked.connect(self.thong_bao)
        nut_hoi.clicked.connect(self.hoi_xoa)
        nut_tep.clicked.connect(self.chon_tep)

    def thong_bao(self) -> None:
        QMessageBox.information(self, "Thông báo", "Đã lưu 3 sinh viên.")

    def hoi_xoa(self) -> None:
        tra_loi = QMessageBox.question(
            self,
            "Xác nhận xoá",
            "Bạn có chắc muốn xoá sinh viên B24DCCN002?",
            QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No,
            QMessageBox.StandardButton.No,  # nút mặc định
        )
        if tra_loi == QMessageBox.StandardButton.Yes:
            self.nhan.setText("Đã xoá B24DCCN002")
        else:
            self.nhan.setText("Không xoá gì cả")

    def chon_tep(self) -> None:
        duong_dan, _ = QFileDialog.getOpenFileName(
            self, "Chọn tệp điểm", "", "Tệp CSV (*.csv);;Mọi tệp (*)"
        )
        if duong_dan:  # chuỗi rỗng nghĩa là người dùng bấm Huỷ
            self.nhan.setText(f"Đã chọn: {duong_dan}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = CuaSoHopThoai()
    cua_so.show()
    sys.exit(app.exec())
