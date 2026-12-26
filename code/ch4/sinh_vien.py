"""Lớp SinhVien dùng trong các ví dụ của mục 4.1."""


class SinhVien:
    """Một sinh viên với mã số, họ tên và danh sách điểm (thang 10)."""

    DIEM_TOI_DA = 10.0                 # thuộc tính lớp (hằng số)

    def __init__(self, ma_sv: str, ho_ten: str,
                 diem: list[float] | None = None) -> None:
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.diem: list[float] = []
        for d in diem or []:
            self.them_diem(d)          # mọi điểm đều được kiểm tra

    @staticmethod
    def diem_hop_le(diem: float) -> bool:
        """Kiểm tra một giá trị có phải điểm hợp lệ hay không."""
        return 0 <= diem <= SinhVien.DIEM_TOI_DA

    def them_diem(self, diem: float) -> None:
        if not self.diem_hop_le(diem):
            raise ValueError(f"Điểm không hợp lệ: {diem}")
        self.diem.append(diem)

    def diem_tb(self) -> float:
        if not self.diem:
            return 0.0
        return sum(self.diem) / len(self.diem)

    def xep_loai(self) -> str:
        tb = self.diem_tb()
        if tb >= 9.0:
            return "Xuất sắc"
        if tb >= 8.0:
            return "Giỏi"
        if tb >= 7.0:
            return "Khá"
        if tb >= 5.0:
            return "Trung bình"
        if tb >= 4.0:
            return "Yếu"
        return "Kém"

    def thanh_dict(self) -> dict:
        """Chuyển đối tượng thành từ điển (để lưu ra tệp JSON)."""
        return {"ma_sv": self.ma_sv, "ho_ten": self.ho_ten,
                "diem": self.diem}

    @classmethod
    def tu_dict(cls, du_lieu: dict) -> SinhVien:
        """Hàm tạo thay thế: tạo sinh viên từ một từ điển."""
        return cls(du_lieu["ma_sv"], du_lieu["ho_ten"],
                   du_lieu.get("diem", []))
