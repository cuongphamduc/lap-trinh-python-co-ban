import sys

from PyQt6.QtWidgets import QApplication, QWidget

app = QApplication(sys.argv)

cua_so = QWidget()
cua_so.setWindowTitle("Cửa sổ đầu tiên")
cua_so.resize(360, 200)
cua_so.show()

sys.exit(app.exec())
