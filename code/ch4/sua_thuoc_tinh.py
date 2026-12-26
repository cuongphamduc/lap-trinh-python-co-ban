class SinhVien:
    """Một sinh viên với mã số, họ tên và danh sách điểm (thang 10)."""

    def __init__(self, ma_sv: str, ho_ten: str) -> None:
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.diem = []                 # ban đầu chưa có điểm nào

    def them_diem(self, diem: float) -> None:
        """Ghi thêm một điểm môn học."""
        self.diem.append(diem)

    def diem_tb(self) -> float:
        """Trả về điểm trung bình; 0.0 nếu chưa có điểm."""
        if not self.diem:
            return 0.0
        return sum(self.diem) / len(self.diem)

    def xep_loai(self) -> str:
        """Xếp loại học lực theo điểm trung bình."""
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


sv = SinhVien("B24DCCN001", "Nguyễn Văn An")
sv.ho_ten = "Nguyễn Văn Anh"       # sửa trực tiếp
sv.diem.append(8.0)
sv.diem.append(15)                 # không ai ngăn cản điểm 15!
sv.ho_tem = "Nguyễn Vân Anh"       # gõ nhầm: tạo ra thuộc tính MỚI

print(sv.ho_ten, sv.diem)
print(list(vars(sv)))               # tên các thuộc tính của sv
