import sys

from PyQt6.QtWidgets import (
    QApplication,
    QFormLayout,
    QHBoxLayout,
    QLabel,
    QLineEdit,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class FormDangNhap(QWidget):
    """Biểu mẫu đăng nhập: bố cục dọc chứa biểu mẫu và một hàng nút."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Đăng nhập")

        tieu_de = QLabel("<h3>Cổng thông tin sinh viên</h3>")

        bieu_mau = QFormLayout()
        self.o_tai_khoan = QLineEdit()
        self.o_mat_khau = QLineEdit()
        self.o_mat_khau.setEchoMode(QLineEdit.EchoMode.Password)
        bieu_mau.addRow("Tài khoản:", self.o_tai_khoan)
        bieu_mau.addRow("Mật khẩu:", self.o_mat_khau)

        hang_nut = QHBoxLayout()
        hang_nut.addStretch()  # "lò xo" đẩy hai nút sang phải
        hang_nut.addWidget(QPushButton("Huỷ"))
        hang_nut.addWidget(QPushButton("Đăng nhập"))

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addWidget(tieu_de)
        bo_cuc.addLayout(bieu_mau)
        bo_cuc.addStretch()  # phần trống dồn về đây khi kéo cao cửa sổ
        bo_cuc.addLayout(hang_nut)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = FormDangNhap()
    cua_so.resize(380, 210)
    cua_so.show()
    sys.exit(app.exec())
