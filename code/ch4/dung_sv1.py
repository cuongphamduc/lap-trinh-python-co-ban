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
sv.them_diem(8.0)
sv.them_diem(7.5)
sv.them_diem(9.0)

print(sv.ho_ten)
print(sv.diem)
print(f"Điểm trung bình: {sv.diem_tb():.2f}")
print(f"Xếp loại: {sv.xep_loai()}")
print(sv.xep_loai())               # cách viết thông thường
print(SinhVien.xep_loai(sv))       # cách Python thực sự thực hiện
an = SinhVien("B24DCCN001", "Nguyễn Văn An")
binh = SinhVien("B24DCCN002", "Trần Thị Bình")
an.them_diem(8.0)
an.them_diem(9.0)
binh.them_diem(6.5)

print(an.ho_ten, an.diem, an.xep_loai())
print(binh.ho_ten, binh.diem, binh.xep_loai())
ban_than = an                      # thêm một tên cho cùng đối tượng
ban_than.them_diem(10.0)

print(an.diem)                     # điểm của An cũng thay đổi
print(ban_than is an, binh is an)
print(type(an))
print(isinstance(an, SinhVien), isinstance(an, str))
