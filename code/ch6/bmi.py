import sys

from PyQt6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QLabel,
    QMessageBox,
    QPushButton,
    QVBoxLayout,
    QWidget,
)

from bmi_logic import phan_loai, tinh_bmi

MAU_CHU = {
    "Thiếu cân": "#2F6DB5",
    "Bình thường": "#3C9D5B",
    "Thừa cân": "#E07B2E",
    "Béo phì": "#C8433B",
}


class MayTinhBMI(QWidget):
    """Cửa sổ tính chỉ số khối cơ thể (BMI)."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Máy tính BMI")

        self.o_can_nang = QDoubleSpinBox()
        self.o_can_nang.setRange(0, 300)
        self.o_can_nang.setSuffix(" kg")
        self.o_can_nang.setValue(60)

        self.o_chieu_cao = QDoubleSpinBox()
        self.o_chieu_cao.setRange(0, 250)
        self.o_chieu_cao.setSuffix(" cm")
        self.o_chieu_cao.setValue(165)

        self.nut_tinh = QPushButton("Tính BMI")
        self.nut_tinh.setDefault(True)
        self.ket_qua = QLabel("Nhập số liệu rồi bấm nút Tính BMI")

        bieu_mau = QFormLayout()
        bieu_mau.addRow("Cân nặng:", self.o_can_nang)
        bieu_mau.addRow("Chiều cao:", self.o_chieu_cao)

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(bieu_mau)
        bo_cuc.addWidget(self.nut_tinh)
        bo_cuc.addWidget(self.ket_qua)

        self.nut_tinh.clicked.connect(self.tinh)

    def tinh(self) -> None:
        can_nang = self.o_can_nang.value()
        chieu_cao = self.o_chieu_cao.value() / 100  # đổi cm sang m
        try:
            bmi = tinh_bmi(can_nang, chieu_cao)
        except ValueError as loi:
            QMessageBox.warning(self, "Dữ liệu chưa hợp lệ", str(loi))
            return
        loai = phan_loai(bmi)
        self.ket_qua.setText(
            f"BMI = <b>{bmi:.1f}</b> – "
            f"<span style='color:{MAU_CHU[loai]}'><b>{loai}</b></span>"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = MayTinhBMI()
    cua_so.resize(320, 170)
    cua_so.show()
    sys.exit(app.exec())
