import json
import sys
from pathlib import Path

from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QLineEdit,
    QListWidget,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

TEP_LUU = Path.home() / ".viec_can_lam.json"


class ViecCanLam(QWidget):
    """Danh sách việc cần làm, tự lưu khi đóng và tự nạp khi mở."""

    def __init__(self, tep_luu: Path = TEP_LUU) -> None:
        super().__init__()
        self.tep_luu = tep_luu
        self.setWindowTitle("Việc cần làm")
        self.o_nhap = QLineEdit()
        self.danh_sach = QListWidget()
        nut_them = QPushButton("Thêm")
        nut_xoa = QPushButton("Xoá mục đang chọn")
        nut_xoa_het = QPushButton("Xoá tất cả")

        hang_nhap = QHBoxLayout()
        hang_nhap.addWidget(self.o_nhap)
        hang_nhap.addWidget(nut_them)
        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(hang_nhap)
        bo_cuc.addWidget(self.danh_sach)
        bo_cuc.addWidget(nut_xoa)
        bo_cuc.addWidget(nut_xoa_het)

        nut_them.clicked.connect(self.them)
        self.o_nhap.returnPressed.connect(self.them)
        nut_xoa.clicked.connect(self.xoa)
        nut_xoa_het.clicked.connect(self.xoa_het)
        self.nap()

    def them(self) -> None:
        viec = self.o_nhap.text().strip()
        if viec:
            self.danh_sach.addItem(viec)
            self.o_nhap.clear()

    def xoa(self) -> None:
        hang = self.danh_sach.currentRow()
        if hang >= 0:
            self.danh_sach.takeItem(hang)

    def xoa_het(self) -> None:
        nut = QMessageBox.StandardButton
        tra_loi = QMessageBox.question(
            self,
            "Xác nhận",
            "Xoá toàn bộ danh sách?",
            nut.Yes | nut.No,
            nut.No,
        )
        if tra_loi == nut.Yes:
            self.danh_sach.clear()

    def cac_viec(self) -> list[str]:
        so_muc = self.danh_sach.count()
        return [self.danh_sach.item(i).text() for i in range(so_muc)]

    def nap(self) -> None:
        if self.tep_luu.exists():
            noi_dung = self.tep_luu.read_text(encoding="utf-8")
            self.danh_sach.addItems(json.loads(noi_dung))

    def closeEvent(self, su_kien) -> None:  # tên do Qt quy định
        noi_dung = json.dumps(self.cac_viec(), ensure_ascii=False)
        self.tep_luu.write_text(noi_dung, encoding="utf-8")
        su_kien.accept()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = ViecCanLam()
    cua_so.show()
    sys.exit(app.exec())
