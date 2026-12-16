"""Lớp KhoSinhVien: lưu trữ sinh viên trong cơ sở dữ liệu SQLite."""
import sqlite3
from dataclasses import dataclass


@dataclass
class SinhVien:
    ma_sv: str
    ho_ten: str
    lop: str
    diem: float | None = None           # None = chưa có điểm


class KhoSinhVien:
    """Bao bọc mọi câu lệnh SQL liên quan đến bảng sinh_vien."""

    def __init__(self, duong_dan: str = ":memory:") -> None:
        self._kn = sqlite3.connect(duong_dan)
        self._kn.row_factory = sqlite3.Row
        with self._kn:
            self._kn.execute("""
                CREATE TABLE IF NOT EXISTS sinh_vien (
                    ma_sv  TEXT PRIMARY KEY,
                    ho_ten TEXT NOT NULL,
                    lop    TEXT NOT NULL,
                    diem   REAL
                )""")

    # ---------- C: Create ----------
    def them(self, sv: SinhVien) -> None:
        """Thêm một sinh viên; ném ValueError nếu mã đã tồn tại."""
        try:
            with self._kn:
                self._kn.execute(
                    "INSERT INTO sinh_vien VALUES (?, ?, ?, ?)",
                    (sv.ma_sv, sv.ho_ten, sv.lop, sv.diem))
        except sqlite3.IntegrityError:
            raise ValueError(f"Mã sinh viên {sv.ma_sv} đã tồn tại")

    def them_nhieu(self, ds: list[SinhVien]) -> int:
        """Thêm cả danh sách trong một giao dịch; trả về số hàng đã thêm."""
        hang = [(sv.ma_sv, sv.ho_ten, sv.lop, sv.diem) for sv in ds]
        with self._kn:
            con_tro = self._kn.executemany(
                "INSERT INTO sinh_vien VALUES (?, ?, ?, ?)", hang)
        return con_tro.rowcount

    # ---------- R: Read ----------
    def tim_theo_ma(self, ma_sv: str) -> SinhVien | None:
        hang = self._kn.execute(
            "SELECT * FROM sinh_vien WHERE ma_sv = ?", (ma_sv,)).fetchone()
        return SinhVien(**hang) if hang else None

    def tim_theo_ten(self, tu_khoa: str) -> list[SinhVien]:
        """Tìm các sinh viên có họ tên chứa tu_khoa."""
        con_tro = self._kn.execute(
            "SELECT * FROM sinh_vien WHERE ho_ten LIKE ? ORDER BY ma_sv",
            (f"%{tu_khoa}%",))
        return [SinhVien(**hang) for hang in con_tro]

    def tat_ca(self, lop: str | None = None) -> list[SinhVien]:
        """Trả về mọi sinh viên, hoặc chỉ sinh viên của một lớp."""
        if lop is None:
            con_tro = self._kn.execute(
                "SELECT * FROM sinh_vien ORDER BY ma_sv")
        else:
            con_tro = self._kn.execute(
                "SELECT * FROM sinh_vien WHERE lop = ? ORDER BY ma_sv",
                (lop,))
        return [SinhVien(**hang) for hang in con_tro]

    # ---------- U: Update ----------
    def cap_nhat_diem(self, ma_sv: str, diem: float) -> bool:
        """Sửa điểm; trả về False nếu không có sinh viên mang mã đó."""
        if not 0 <= diem <= 10:
            raise ValueError("Điểm phải nằm trong đoạn [0, 10]")
        with self._kn:
            con_tro = self._kn.execute(
                "UPDATE sinh_vien SET diem = ? WHERE ma_sv = ?",
                (diem, ma_sv))
        return con_tro.rowcount == 1

    # ---------- D: Delete ----------
    def xoa(self, ma_sv: str) -> bool:
        with self._kn:
            con_tro = self._kn.execute(
                "DELETE FROM sinh_vien WHERE ma_sv = ?", (ma_sv,))
        return con_tro.rowcount == 1

    # ---------- Thống kê ----------
    def thong_ke_theo_lop(self) -> list[tuple[str, int, float]]:
        """Trả về danh sách (lớp, sĩ số, điểm trung bình)."""
        con_tro = self._kn.execute("""
            SELECT lop, COUNT(*), ROUND(AVG(diem), 2)
            FROM sinh_vien GROUP BY lop ORDER BY lop""")
        return [tuple(hang) for hang in con_tro]

    def dong(self) -> None:
        self._kn.close()
