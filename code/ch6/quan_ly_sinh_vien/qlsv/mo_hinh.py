"""Tầng mô hình: lớp SinhVien và các phép tính trên danh sách sinh viên.

Module này không biết gì về cơ sở dữ liệu hay giao diện, nên có thể kiểm
thử độc lập và dùng lại ở chương trình khác.
"""

from dataclasses import asdict, dataclass
from datetime import date

CAC_XEP_LOAI = ["Xuất sắc", "Giỏi", "Khá", "Trung bình", "Yếu", "Kém"]


class DuLieuKhongHopLe(ValueError):
    """Ngoại lệ báo dữ liệu sinh viên sai quy định."""


@dataclass
class SinhVien:
    """Một sinh viên với mã, họ tên, lớp, năm sinh và điểm trung bình."""

    ma_sv: str
    ho_ten: str
    lop: str
    nam_sinh: int
    diem_tb: float

    def __post_init__(self) -> None:
        # Chuẩn hoá: bỏ khoảng trắng thừa, viết hoa mã và lớp
        self.ma_sv = self.ma_sv.strip().upper()
        self.ho_ten = " ".join(self.ho_ten.split())
        self.lop = self.lop.strip().upper()
        self.kiem_tra()

    def kiem_tra(self) -> None:
        """Phát ngoại lệ DuLieuKhongHopLe nếu có trường sai."""
        if not self.ma_sv.isalnum():
            raise DuLieuKhongHopLe("Mã sinh viên chỉ gồm chữ cái và chữ số")
        if not self.ho_ten:
            raise DuLieuKhongHopLe("Họ tên không được để trống")
        if not self.lop:
            raise DuLieuKhongHopLe("Lớp không được để trống")
        nam_nay = date.today().year
        if not 1950 <= self.nam_sinh <= nam_nay - 15:
            raise DuLieuKhongHopLe(
                f"Năm sinh phải trong khoảng 1950–{nam_nay - 15}"
            )
        if not 0 <= self.diem_tb <= 10:
            raise DuLieuKhongHopLe("Điểm trung bình phải từ 0 đến 10")

    @property
    def xep_loai(self) -> str:
        """Xếp loại học lực theo thang điểm 10."""
        nguong = [
            (9, "Xuất sắc"),
            (8, "Giỏi"),
            (6.5, "Khá"),
            (5, "Trung bình"),
            (4, "Yếu"),
        ]
        for diem_san, ten_loai in nguong:
            if self.diem_tb >= diem_san:
                return ten_loai
        return "Kém"

    @property
    def ten(self) -> str:
        """Tên gọi (từ cuối của họ tên), dùng khi sắp xếp theo tên."""
        return self.ho_ten.split()[-1]

    def thanh_dict(self) -> dict:
        return asdict(self)

    @classmethod
    def tu_dict(cls, du_lieu: dict) -> SinhVien:
        """Tạo sinh viên từ dict (đọc từ CSV/JSON nên giá trị là chuỗi)."""
        try:
            nam_sinh = int(du_lieu["nam_sinh"])
            diem_tb = float(du_lieu["diem_tb"])
            ma_sv, ho_ten, lop = (
                str(du_lieu[khoa]) for khoa in ("ma_sv", "ho_ten", "lop")
            )
        except KeyError as loi:
            raise DuLieuKhongHopLe(f"Thiếu trường {loi}") from None
        except TypeError, ValueError:
            raise DuLieuKhongHopLe("Năm sinh và điểm phải là số") from None
        return cls(ma_sv, ho_ten, lop, nam_sinh, diem_tb)


@dataclass
class ThongKe:
    """Kết quả thống kê một danh sách sinh viên."""

    si_so: int
    diem_tb: float
    cao_nhat: SinhVien | None
    thap_nhat: SinhVien | None
    theo_xep_loai: dict[str, int]

    @property
    def ti_le_dat(self) -> float:
        """Tỉ lệ phần trăm sinh viên có điểm từ 5 trở lên."""
        if self.si_so == 0:
            return 0.0
        so_dat = sum(
            so
            for loai, so in self.theo_xep_loai.items()
            if loai not in ("Yếu", "Kém")
        )
        return 100 * so_dat / self.si_so


def thong_ke(ds_sinh_vien: list[SinhVien]) -> ThongKe:
    """Tính sĩ số, điểm trung bình, cao/thấp nhất, số lượng mỗi xếp loại."""
    dem = dict.fromkeys(CAC_XEP_LOAI, 0)
    for sv in ds_sinh_vien:
        dem[sv.xep_loai] += 1
    if not ds_sinh_vien:
        return ThongKe(0, 0.0, None, None, dem)
    tong = sum(sv.diem_tb for sv in ds_sinh_vien)
    return ThongKe(
        si_so=len(ds_sinh_vien),
        diem_tb=tong / len(ds_sinh_vien),
        cao_nhat=max(ds_sinh_vien, key=lambda sv: sv.diem_tb),
        thap_nhat=min(ds_sinh_vien, key=lambda sv: sv.diem_tb),
        theo_xep_loai=dem,
    )
