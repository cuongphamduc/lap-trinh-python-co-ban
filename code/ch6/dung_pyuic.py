import sys

from PyQt6.QtWidgets import QApplication, QWidget

from ui_form_sinh_vien import Ui_FormSinhVien


class FormSinhVien(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.ui = Ui_FormSinhVien()
        self.ui.setupUi(self)  # dựng các widget lên cửa sổ này
        self.ui.nut_them.clicked.connect(self.them)

    def them(self) -> None:
        ho_ten = self.ui.o_ho_ten.text().strip()
        if ho_ten:
            diem = self.ui.o_diem.value()
            self.ui.danh_sach.addItem(f"{ho_ten}: {diem:.2f}")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    cua_so = FormSinhVien()
    cua_so.show()
    sys.exit(app.exec())
