import sys

from PyQt6.QtWidgets import (
    QApplication,
    QDoubleSpinBox,
    QFormLayout,
    QWidget,
)


class DoiNhietDo(QWidget):
    """Hai ô nhập độ C và độ F tự cập nhật lẫn nhau."""

    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Đổi nhiệt độ")
        self.o_c = QDoubleSpinBox()
        self.o_f = QDoubleSpinBox()
        for o in (self.o_c, self.o_f):
            o.setRange(-500, 1000)
        self.o_f.setValue(32)

        bo_cuc = QFormLayout(self)
        bo_cuc.addRow("Độ C:", self.o_c)
        bo_cuc.addRow("Độ F:", self.o_f)

        self.o_c.valueChanged.connect(self.c_sang_f)
        self.o_f.valueChanged.connect(self.f_sang_c)

    def c_sang_f(self, do_c: float) -> None:
        self.o_f.blockSignals(True)  # không để ô F gọi ngược lại
        self.o_f.setValue(do_c * 9 / 5 + 32)
        self.o_f.blockSignals(False)

    def f_sang_c(self, do_f: float) -> None:
        self.o_c.blockSignals(True)
        self.o_c.setValue((do_f - 32) * 5 / 9)
        self.o_c.blockSignals(False)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = DoiNhietDo()
    cua_so.show()
    sys.exit(app.exec())
