"""Tầng giao diện: cửa sổ chính và các hộp thoại PyQt6.

Giao diện chỉ làm ba việc: lấy dữ liệu người dùng nhập, gọi tầng mô hình
và kho dữ liệu, rồi hiển thị kết quả. Không có câu SQL nào ở đây.
"""

from datetime import date

from PyQt6.QtCore import Qt
from PyQt6.QtGui import QAction, QColor, QKeySequence
from PyQt6.QtWidgets import (
    QComboBox,
    QDialog,
    QDialogButtonBox,
    QDoubleSpinBox,
    QFileDialog,
    QFormLayout,
    QHBoxLayout,
    QHeaderView,
    QLabel,
    QLineEdit,
    QMainWindow,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QSpinBox,
    QTableWidget,
    QTableWidgetItem,
    QVBoxLayout,
    QWidget,
)

from qlsv import __version__
from qlsv.kho_du_lieu import KhoSinhVien, TrungMaSinhVien
from qlsv.mo_hinh import DuLieuKhongHopLe, SinhVien, ThongKe, thong_ke
from qlsv.tai_nguyen import duong_dan_tai_nguyen

TIEU_DE_COT = [
    "Mã SV",
    "Họ và tên",
    "Lớp",
    "Năm sinh",
    "Điểm TB",
    "Xếp loại",
]
TAT_CA_LOP = "Tất cả các lớp"
MAU_CANH_BAO = QColor("#C8433B")


class OSo(QTableWidgetItem):
    """Ô chứa số: hiển thị theo định dạng, sắp xếp theo giá trị số."""

    def __init__(self, gia_tri: float, dinh_dang: str = "{}") -> None:
        super().__init__(dinh_dang.format(gia_tri))
        self.gia_tri = gia_tri
        self.setTextAlignment(
            Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignVCenter
        )

    def __lt__(self, khac: OSo) -> bool:
        return self.gia_tri < khac.gia_tri


class HopThoaiSinhVien(QDialog):
    """Hộp thoại nhập thông tin: dùng chung cho cả thêm mới và sửa."""

    def __init__(
        self,
        cha: QWidget | None = None,
        sinh_vien: SinhVien | None = None,
        cac_lop: list[str] | None = None,
    ) -> None:
        super().__init__(cha)
        self.dang_sua = sinh_vien is not None
        self.ket_qua: SinhVien | None = None
        self.setWindowTitle(
            "Sửa thông tin sinh viên" if self.dang_sua else "Thêm sinh viên"
        )
        self.setMinimumWidth(360)

        self.o_ma = QLineEdit()
        self.o_ma.setPlaceholderText("Ví dụ: B24DCCN011")
        self.o_ho_ten = QLineEdit()
        self.o_lop = QComboBox()
        self.o_lop.setEditable(True)  # chọn lớp có sẵn hoặc gõ lớp mới
        self.o_lop.addItems(cac_lop or [])
        self.o_nam_sinh = QSpinBox()
        self.o_nam_sinh.setRange(1950, date.today().year - 15)
        self.o_nam_sinh.setValue(date.today().year - 18)
        self.o_diem = QDoubleSpinBox()
        self.o_diem.setRange(0, 10)
        self.o_diem.setDecimals(1)
        self.o_diem.setSingleStep(0.1)
        self.nhan_loi = QLabel()
        self.nhan_loi.setStyleSheet("color: #C8433B")

        bieu_mau = QFormLayout()
        bieu_mau.addRow("Mã sinh viên:", self.o_ma)
        bieu_mau.addRow("Họ và tên:", self.o_ho_ten)
        bieu_mau.addRow("Lớp:", self.o_lop)
        bieu_mau.addRow("Năm sinh:", self.o_nam_sinh)
        bieu_mau.addRow("Điểm trung bình:", self.o_diem)

        kieu_nut = QDialogButtonBox.StandardButton
        hop_nut = QDialogButtonBox(kieu_nut.Save | kieu_nut.Cancel)
        hop_nut.button(kieu_nut.Save).setText("Lưu")
        hop_nut.button(kieu_nut.Cancel).setText("Huỷ")
        hop_nut.accepted.connect(self.accept)
        hop_nut.rejected.connect(self.reject)

        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(bieu_mau)
        bo_cuc.addWidget(self.nhan_loi)
        bo_cuc.addWidget(hop_nut)

        if sinh_vien is not None:
            self.dien_du_lieu(sinh_vien)

    def dien_du_lieu(self, sv: SinhVien) -> None:
        self.o_ma.setText(sv.ma_sv)
        self.o_ma.setEnabled(False)  # mã là khoá chính, không cho sửa
        self.o_ho_ten.setText(sv.ho_ten)
        self.o_lop.setCurrentText(sv.lop)
        self.o_nam_sinh.setValue(sv.nam_sinh)
        self.o_diem.setValue(sv.diem_tb)

    def accept(self) -> None:
        """Chỉ đóng hộp thoại khi dữ liệu hợp lệ."""
        try:
            self.ket_qua = SinhVien(
                ma_sv=self.o_ma.text(),
                ho_ten=self.o_ho_ten.text(),
                lop=self.o_lop.currentText(),
                nam_sinh=self.o_nam_sinh.value(),
                diem_tb=round(self.o_diem.value(), 1),
            )
        except DuLieuKhongHopLe as loi:
            self.nhan_loi.setText(f"Lỗi: {loi}")
            return
        super().accept()


class HopThoaiThongKe(QDialog):
    """Hộp thoại hiển thị kết quả thống kê bằng nhãn và thanh tiến độ."""

    def __init__(
        self, ket_qua: ThongKe, pham_vi: str, cha: QWidget | None = None
    ) -> None:
        super().__init__(cha)
        self.setWindowTitle("Thống kê")
        self.setMinimumWidth(400)

        bieu_mau = QFormLayout()
        bieu_mau.addRow("Phạm vi:", QLabel(f"<b>{pham_vi}</b>"))
        bieu_mau.addRow("Sĩ số:", QLabel(f"{ket_qua.si_so} sinh viên"))
        bieu_mau.addRow(
            "Điểm trung bình:", QLabel(f"{ket_qua.diem_tb:.2f}")
        )
        for ten, sv in (
            ("Cao nhất:", ket_qua.cao_nhat),
            ("Thấp nhất:", ket_qua.thap_nhat),
        ):
            mo_ta = f"{sv.ho_ten} ({sv.diem_tb:.1f})" if sv else "–"
            bieu_mau.addRow(ten, QLabel(mo_ta))
        bieu_mau.addRow("Tỉ lệ đạt:", QLabel(f"{ket_qua.ti_le_dat:.1f} %"))

        bieu_mau.addRow(QLabel("<b>Phân bố xếp loại</b>"))
        for loai, so_luong in ket_qua.theo_xep_loai.items():
            thanh = QProgressBar()
            thanh.setRange(0, max(ket_qua.si_so, 1))
            thanh.setValue(so_luong)
            thanh.setFormat("%v sinh viên")
            bieu_mau.addRow(f"{loai}:", thanh)

        nut_dong = QPushButton("Đóng")
        nut_dong.clicked.connect(self.accept)
        bo_cuc = QVBoxLayout(self)
        bo_cuc.addLayout(bieu_mau)
        bo_cuc.addWidget(nut_dong, alignment=Qt.AlignmentFlag.AlignRight)


class CuaSoChinh(QMainWindow):
    """Cửa sổ chính: bảng sinh viên, ô tìm kiếm, các nút và menu."""

    def __init__(self, kho: KhoSinhVien) -> None:
        super().__init__()
        self.kho = kho
        self.setWindowTitle("Quản lý sinh viên")
        self.resize(760, 420)
        self.tao_vung_trung_tam()
        self.tao_menu()
        self.noi_tin_hieu()
        self.nap_lai()

    # ------------------------------------------------ dựng giao diện
    def tao_vung_trung_tam(self) -> None:
        self.o_tim = QLineEdit()
        self.o_tim.setPlaceholderText("Tìm theo mã hoặc họ tên...")
        self.o_tim.setClearButtonEnabled(True)
        self.o_loc_lop = QComboBox()

        self.bang = QTableWidget(0, len(TIEU_DE_COT))
        self.bang.setHorizontalHeaderLabels(TIEU_DE_COT)
        self.bang.setSelectionBehavior(
            QTableWidget.SelectionBehavior.SelectRows
        )
        self.bang.setSelectionMode(
            QTableWidget.SelectionMode.SingleSelection
        )
        self.bang.setEditTriggers(QTableWidget.EditTrigger.NoEditTriggers)
        self.bang.setAlternatingRowColors(True)
        self.bang.verticalHeader().setVisible(False)
        self.bang.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        self.bang.setSortingEnabled(True)
        self.bang.sortByColumn(0, Qt.SortOrder.AscendingOrder)

        self.nut_them = QPushButton("Thêm...")
        self.nut_sua = QPushButton("Sửa...")
        self.nut_xoa = QPushButton("Xoá")
        self.nut_thong_ke = QPushButton("Thống kê")

        hang_tim = QHBoxLayout()
        hang_tim.addWidget(QLabel("Tìm kiếm:"))
        hang_tim.addWidget(self.o_tim, 1)
        hang_tim.addWidget(self.o_loc_lop)

        hang_nut = QHBoxLayout()
        hang_nut.addWidget(self.nut_them)
        hang_nut.addWidget(self.nut_sua)
        hang_nut.addWidget(self.nut_xoa)
        hang_nut.addStretch()
        hang_nut.addWidget(self.nut_thong_ke)

        vung = QWidget()
        bo_cuc = QVBoxLayout(vung)
        bo_cuc.addLayout(hang_tim)
        bo_cuc.addWidget(self.bang)
        bo_cuc.addLayout(hang_nut)
        self.setCentralWidget(vung)

    def tao_hanh_dong(self, ten: str, ham_xu_ly, phim_tat=None) -> QAction:
        hanh_dong = QAction(ten, self)
        if phim_tat is not None:
            hanh_dong.setShortcut(phim_tat)
        hanh_dong.triggered.connect(ham_xu_ly)
        return hanh_dong

    def tao_menu(self) -> None:
        phim = QKeySequence.StandardKey
        menu_tep = self.menuBar().addMenu("&Tệp")
        menu_tep.addAction(
            self.tao_hanh_dong("&Nhập từ CSV...", self.nhap_csv, "Ctrl+I")
        )
        menu_tep.addAction(
            self.tao_hanh_dong("Xuất ra &CSV...", self.xuat_csv, "Ctrl+E")
        )
        menu_tep.addAction(
            self.tao_hanh_dong("Xuất ra &JSON...", self.xuat_json)
        )
        menu_tep.addSeparator()
        menu_tep.addAction(
            self.tao_hanh_dong("Nạp dữ liệu &mẫu", self.nap_du_lieu_mau)
        )
        menu_tep.addSeparator()
        menu_tep.addAction(
            self.tao_hanh_dong("T&hoát", self.close, "Ctrl+Q")
        )

        menu_sv = self.menuBar().addMenu("&Sinh viên")
        menu_sv.addAction(
            self.tao_hanh_dong("&Thêm...", self.them, phim.New)
        )
        menu_sv.addAction(self.tao_hanh_dong("&Sửa...", self.sua, "F2"))
        menu_sv.addAction(self.tao_hanh_dong("&Xoá", self.xoa, phim.Delete))
        menu_sv.addSeparator()
        menu_sv.addAction(
            self.tao_hanh_dong("Thố&ng kê", self.xem_thong_ke, "Ctrl+T")
        )

        menu_tro_giup = self.menuBar().addMenu("Trợ &giúp")
        menu_tro_giup.addAction(
            self.tao_hanh_dong("&Giới thiệu", self.gioi_thieu)
        )

    def noi_tin_hieu(self) -> None:
        self.o_tim.textChanged.connect(self.nap_lai)
        self.o_loc_lop.currentIndexChanged.connect(self.nap_lai)
        self.bang.itemSelectionChanged.connect(self.cap_nhat_nut)
        self.bang.itemDoubleClicked.connect(self.sua)
        self.nut_them.clicked.connect(self.them)
        self.nut_sua.clicked.connect(self.sua)
        self.nut_xoa.clicked.connect(self.xoa)
        self.nut_thong_ke.clicked.connect(self.xem_thong_ke)

    # ------------------------------------------------ hiển thị dữ liệu
    def lop_dang_loc(self) -> str:
        lop = self.o_loc_lop.currentText()
        return "" if lop == TAT_CA_LOP else lop

    def danh_sach_dang_hien(self) -> list[SinhVien]:
        return self.kho.tim(self.o_tim.text(), self.lop_dang_loc())

    def cap_nhat_loc_lop(self) -> None:
        """Làm mới danh sách lớp, giữ nguyên lớp đang chọn."""
        dang_chon = self.o_loc_lop.currentText()
        self.o_loc_lop.blockSignals(True)  # tạm ngắt tín hiệu khi sửa
        self.o_loc_lop.clear()
        self.o_loc_lop.addItems([TAT_CA_LOP, *self.kho.cac_lop()])
        vi_tri = self.o_loc_lop.findText(dang_chon)
        self.o_loc_lop.setCurrentIndex(max(vi_tri, 0))
        self.o_loc_lop.blockSignals(False)

    def nap_lai(self) -> None:
        """Đọc lại dữ liệu từ kho theo điều kiện tìm kiếm và vẽ lại bảng."""
        self.cap_nhat_loc_lop()
        ds = self.danh_sach_dang_hien()
        self.bang.setSortingEnabled(False)  # tránh xáo trộn khi đang điền
        self.bang.setRowCount(len(ds))
        for hang, sv in enumerate(ds):
            self.dien_hang(hang, sv)
        self.bang.setSortingEnabled(True)
        self.bang.resizeColumnsToContents()
        self.bang.horizontalHeader().setSectionResizeMode(
            1, QHeaderView.ResizeMode.Stretch
        )
        self.statusBar().showMessage(
            f"Đang hiển thị {len(ds)}/{self.kho.dem()} sinh viên"
        )
        self.cap_nhat_nut()

    def dien_hang(self, hang: int, sv: SinhVien) -> None:
        cac_o = [
            QTableWidgetItem(sv.ma_sv),
            QTableWidgetItem(sv.ho_ten),
            QTableWidgetItem(sv.lop),
            OSo(sv.nam_sinh),
            OSo(sv.diem_tb, "{:.1f}"),
            QTableWidgetItem(sv.xep_loai),
        ]
        for cot, o in enumerate(cac_o):
            if sv.diem_tb < 5 and cot >= 4:
                o.setForeground(MAU_CANH_BAO)
            self.bang.setItem(hang, cot, o)

    def cap_nhat_nut(self) -> None:
        co_chon = self.bang.currentRow() >= 0 and bool(
            self.bang.selectedItems()
        )
        self.nut_sua.setEnabled(co_chon)
        self.nut_xoa.setEnabled(co_chon)

    def sinh_vien_dang_chon(self) -> SinhVien | None:
        if not self.bang.selectedItems():
            return None
        ma_sv = self.bang.item(self.bang.currentRow(), 0).text()
        return self.kho.lay(ma_sv)

    # ------------------------------------------------ các hàm xử lý
    def them(self) -> None:
        hop = HopThoaiSinhVien(self, cac_lop=self.kho.cac_lop())
        if hop.exec() != QDialog.DialogCode.Accepted:
            return
        try:
            self.kho.them(hop.ket_qua)
        except TrungMaSinhVien as loi:
            QMessageBox.warning(self, "Không thêm được", str(loi))
            return
        self.nap_lai()
        self.statusBar().showMessage(f"Đã thêm {hop.ket_qua.ho_ten}", 4000)

    def sua(self) -> None:
        sv = self.sinh_vien_dang_chon()
        if sv is None:
            return
        hop = HopThoaiSinhVien(self, sv, self.kho.cac_lop())
        if hop.exec() == QDialog.DialogCode.Accepted:
            self.kho.sua(hop.ket_qua)
            self.nap_lai()

    def tao_hop_xac_nhan_xoa(self, sv: SinhVien) -> QMessageBox:
        hop = QMessageBox(self)
        hop.setIcon(QMessageBox.Icon.Question)
        hop.setWindowTitle("Xác nhận xoá")
        hop.setText(f"Xoá sinh viên <b>{sv.ho_ten}</b> ({sv.ma_sv})?")
        hop.setInformativeText("Thao tác này không thể hoàn tác.")
        self.nut_dong_y_xoa = hop.addButton(
            "Xoá", QMessageBox.ButtonRole.DestructiveRole
        )
        nut_huy = hop.addButton("Huỷ", QMessageBox.ButtonRole.RejectRole)
        hop.setDefaultButton(nut_huy)
        return hop

    def xoa(self) -> None:
        sv = self.sinh_vien_dang_chon()
        if sv is None:
            return
        hop = self.tao_hop_xac_nhan_xoa(sv)
        hop.exec()
        if hop.clickedButton() is self.nut_dong_y_xoa:
            self.kho.xoa(sv.ma_sv)
            self.nap_lai()
            self.statusBar().showMessage(f"Đã xoá {sv.ho_ten}", 4000)

    def xem_thong_ke(self) -> None:
        pham_vi = self.lop_dang_loc() or TAT_CA_LOP
        ket_qua = thong_ke(self.kho.tim(lop=self.lop_dang_loc()))
        HopThoaiThongKe(ket_qua, pham_vi, self).exec()

    def nhap_csv(self) -> None:
        ten, _ = QFileDialog.getOpenFileName(
            self, "Nhập từ CSV", "", "Tệp CSV (*.csv)"
        )
        if ten:
            self.nhap_tu_tep(ten)

    def nap_du_lieu_mau(self) -> None:
        self.nhap_tu_tep(duong_dan_tai_nguyen("du_lieu/mau.csv"))

    def nhap_tu_tep(self, duong_dan) -> None:
        try:
            so_them, cac_loi = self.kho.nhap_csv(duong_dan)
        except (OSError, UnicodeDecodeError) as loi:
            QMessageBox.critical(self, "Không đọc được tệp", str(loi))
            return
        self.nap_lai()
        thong_bao = f"Đã thêm {so_them} sinh viên."
        if cac_loi:
            thong_bao += f"\nBỏ qua {len(cac_loi)} dòng:\n"
            thong_bao += "\n".join(cac_loi[:10])
        QMessageBox.information(self, "Kết quả nhập", thong_bao)

    def xuat_csv(self) -> None:
        self.xuat("CSV", "sinh_vien.csv", self.kho.xuat_csv)

    def xuat_json(self) -> None:
        self.xuat("JSON", "sinh_vien.json", self.kho.xuat_json)

    def xuat(self, kieu: str, ten_goi_y: str, ham_xuat) -> None:
        ten, _ = QFileDialog.getSaveFileName(
            self,
            f"Xuất ra {kieu}",
            ten_goi_y,
            f"Tệp {kieu} (*.{kieu.lower()})",
        )
        if not ten:
            return
        try:
            so_luong = ham_xuat(ten)
        except OSError as loi:
            QMessageBox.critical(self, "Không ghi được tệp", str(loi))
            return
        self.statusBar().showMessage(
            f"Đã xuất {so_luong} sinh viên ra {ten}", 5000
        )

    def gioi_thieu(self) -> None:
        QMessageBox.about(
            self,
            "Giới thiệu",
            f"<b>Quản lý sinh viên {__version__}</b><br>"
            "Dự án tổng hợp chương 6 – Lập trình Python cơ bản.",
        )
