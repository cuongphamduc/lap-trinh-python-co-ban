"""Tầng kho dữ liệu: lưu và truy vấn sinh viên trong SQLite, xuất/nhập tệp.

Giao diện chỉ gọi các phương thức của lớp KhoSinhVien, không viết SQL.
"""

import csv
import json
import sqlite3
from pathlib import Path

from qlsv.mo_hinh import DuLieuKhongHopLe, SinhVien

CAC_COT = ["ma_sv", "ho_ten", "lop", "nam_sinh", "diem_tb"]

SQL_TAO_BANG = """
CREATE TABLE IF NOT EXISTS sinh_vien (
    ma_sv    TEXT PRIMARY KEY,
    ho_ten   TEXT NOT NULL,
    lop      TEXT NOT NULL,
    nam_sinh INTEGER NOT NULL,
    diem_tb  REAL NOT NULL
)
"""


class TrungMaSinhVien(Exception):
    """Thêm sinh viên có mã đã tồn tại."""


class KhongTimThay(Exception):
    """Sửa hoặc xoá sinh viên có mã không tồn tại."""


class KhoSinhVien:
    """Kho lưu sinh viên trong một tệp SQLite (hoặc trong bộ nhớ)."""

    def __init__(self, duong_dan: str | Path = ":memory:") -> None:
        self.ket_noi = sqlite3.connect(duong_dan)
        self.ket_noi.row_factory = sqlite3.Row
        self.ket_noi.execute(SQL_TAO_BANG)
        self.ket_noi.commit()

    def dong(self) -> None:
        self.ket_noi.close()

    # ----- Thêm, sửa, xoá -----
    def them(self, sv: SinhVien) -> None:
        try:
            with self.ket_noi:  # tự commit, có lỗi thì tự rollback
                self.ket_noi.execute(
                    "INSERT INTO sinh_vien VALUES (?, ?, ?, ?, ?)",
                    (sv.ma_sv, sv.ho_ten, sv.lop, sv.nam_sinh, sv.diem_tb),
                )
        except sqlite3.IntegrityError:
            raise TrungMaSinhVien(
                f"Mã sinh viên {sv.ma_sv} đã tồn tại"
            ) from None

    def sua(self, sv: SinhVien) -> None:
        """Cập nhật thông tin sinh viên có mã sv.ma_sv."""
        with self.ket_noi:
            con_tro = self.ket_noi.execute(
                "UPDATE sinh_vien SET ho_ten = ?, lop = ?, nam_sinh = ?, "
                "diem_tb = ? WHERE ma_sv = ?",
                (sv.ho_ten, sv.lop, sv.nam_sinh, sv.diem_tb, sv.ma_sv),
            )
        if con_tro.rowcount == 0:
            raise KhongTimThay(f"Không có sinh viên mã {sv.ma_sv}")

    def xoa(self, ma_sv: str) -> None:
        with self.ket_noi:
            con_tro = self.ket_noi.execute(
                "DELETE FROM sinh_vien WHERE ma_sv = ?", (ma_sv,)
            )
        if con_tro.rowcount == 0:
            raise KhongTimThay(f"Không có sinh viên mã {ma_sv}")

    # ----- Truy vấn -----
    def lay(self, ma_sv: str) -> SinhVien | None:
        hang = self.ket_noi.execute(
            "SELECT * FROM sinh_vien WHERE ma_sv = ?", (ma_sv,)
        ).fetchone()
        return SinhVien(**hang) if hang else None

    def tim(self, tu_khoa: str = "", lop: str = "") -> list[SinhVien]:
        """Tìm theo mã hoặc họ tên chứa từ khoá; lọc theo lớp nếu có."""
        sql = (
            "SELECT * FROM sinh_vien WHERE (ma_sv LIKE ? OR ho_ten LIKE ?) "
        )
        mau = f"%{tu_khoa.strip()}%"
        tham_so = [mau, mau]
        if lop:
            sql += "AND lop = ? "
            tham_so.append(lop)
        sql += "ORDER BY ma_sv"
        cac_hang = self.ket_noi.execute(sql, tham_so).fetchall()
        return [SinhVien(**hang) for hang in cac_hang]

    def tat_ca(self) -> list[SinhVien]:
        return self.tim()

    def cac_lop(self) -> list[str]:
        cac_hang = self.ket_noi.execute(
            "SELECT DISTINCT lop FROM sinh_vien ORDER BY lop"
        ).fetchall()
        return [hang["lop"] for hang in cac_hang]

    def dem(self) -> int:
        return self.ket_noi.execute(
            "SELECT COUNT(*) FROM sinh_vien"
        ).fetchone()[0]

    # ----- Xuất, nhập tệp -----
    def xuat_csv(self, duong_dan: str | Path) -> int:
        """Ghi toàn bộ sinh viên ra tệp CSV, trả về số dòng đã ghi."""
        ds = self.tat_ca()
        # utf-8-sig: để Excel hiển thị đúng tiếng Việt
        with open(duong_dan, "w", newline="", encoding="utf-8-sig") as tep:
            ghi = csv.DictWriter(tep, fieldnames=CAC_COT)
            ghi.writeheader()
            for sv in ds:
                ghi.writerow(sv.thanh_dict())
        return len(ds)

    def xuat_json(self, duong_dan: str | Path) -> int:
        ds = [sv.thanh_dict() for sv in self.tat_ca()]
        noi_dung = json.dumps(ds, ensure_ascii=False, indent=2)
        Path(duong_dan).write_text(noi_dung, encoding="utf-8")
        return len(ds)

    def nhap_csv(self, duong_dan: str | Path) -> tuple[int, list[str]]:
        """Nhập sinh viên từ tệp CSV.

        Trả về (số sinh viên đã thêm, danh sách mô tả các dòng bị bỏ qua).
        Dòng sai dữ liệu hoặc trùng mã bị bỏ qua, không làm hỏng cả lượt.
        """
        so_them = 0
        cac_loi: list[str] = []
        with open(duong_dan, newline="", encoding="utf-8-sig") as tep:
            for so_dong, hang in enumerate(csv.DictReader(tep), start=2):
                try:
                    self.them(SinhVien.tu_dict(hang))
                    so_them += 1
                except (DuLieuKhongHopLe, TrungMaSinhVien) as loi:
                    cac_loi.append(f"Dòng {so_dong}: {loi}")
        return so_them, cac_loi
