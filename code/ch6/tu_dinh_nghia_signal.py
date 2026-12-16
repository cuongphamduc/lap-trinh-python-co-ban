import sys

from PyQt6.QtCore import QObject, pyqtSignal
from PyQt6.QtWidgets import QApplication


class BangDiem(QObject):
    """Đối tượng tự phát tín hiệu khi có điểm mới được ghi."""

    da_ghi_diem = pyqtSignal(str, float)  # tín hiệu mang (mã SV, điểm)

    def ghi_diem(self, ma_sv: str, diem: float) -> None:
        # ... lưu điểm vào đâu đó ...
        self.da_ghi_diem.emit(ma_sv, diem)


def in_thong_bao(ma_sv: str, diem: float) -> None:
    print(f"Nhận tín hiệu: {ma_sv} vừa có điểm {diem}")


app = QApplication(sys.argv)
bang_diem = BangDiem()
bang_diem.da_ghi_diem.connect(in_thong_bao)
bang_diem.da_ghi_diem.connect(
    lambda ma, d: print("Đạt" if d >= 4 else "Trượt")
)
bang_diem.ghi_diem("B24DCCN001", 8.5)
bang_diem.ghi_diem("B24DCCN002", 3.0)
