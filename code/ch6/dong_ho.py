import sys
from datetime import datetime

from PyQt6.QtCore import QTimer
from PyQt6.QtWidgets import QApplication, QLabel

app = QApplication(sys.argv)
nhan = QLabel()
nhan.setWindowTitle("Đồng hồ")


def cap_nhat() -> None:
    nhan.setText(datetime.now().strftime("<h1>%H:%M:%S</h1>"))


dong_ho = QTimer()
dong_ho.timeout.connect(cap_nhat)  # cứ hết giờ là phát tín hiệu timeout
dong_ho.start(1000)  # chu kỳ 1000 mili giây
cap_nhat()

nhan.show()
sys.exit(app.exec())
