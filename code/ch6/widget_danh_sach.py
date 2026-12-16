import sys

from PyQt6.QtWidgets import (
    QApplication,
    QHBoxLayout,
    QListWidget,
    QTableWidget,
    QTableWidgetItem,
    QTextEdit,
    QWidget,
)

DU_LIEU = [
    ("B24DCCN001", "Nguyễn Văn An", 8.5),
    ("B24DCCN002", "Trần Thị Bình", 7.0),
    ("B24DCCN003", "Lê Minh Châu", 9.2),
]


class CuaSoDanhSach(QWidget):
    """Ba widget chứa nhiều dòng: danh sách, bảng, ô văn bản."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Danh sách, bảng và văn bản nhiều dòng")
        bo_cuc = QHBoxLayout(self)

        danh_sach = QListWidget()
        for _, ho_ten, _ in DU_LIEU:
            danh_sach.addItem(ho_ten)
        danh_sach.setCurrentRow(1)
        bo_cuc.addWidget(danh_sach, 2)

        bang = QTableWidget(len(DU_LIEU), 3)
        bang.setHorizontalHeaderLabels(["Mã SV", "Họ tên", "Điểm"])
        for hang, sv in enumerate(DU_LIEU):
            for cot, gia_tri in enumerate(sv):
                bang.setItem(hang, cot, QTableWidgetItem(str(gia_tri)))
        bang.resizeColumnsToContents()
        bo_cuc.addWidget(bang, 4)

        van_ban = QTextEdit()
        van_ban.setPlainText("Ghi chú:\n- Họp lớp thứ Sáu\n- Nộp bài tập 3")
        bo_cuc.addWidget(van_ban, 3)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = CuaSoDanhSach()
    cua_so.resize(700, 190)
    cua_so.show()
    sys.exit(app.exec())
