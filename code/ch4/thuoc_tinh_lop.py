class SinhVien:
    truong = "Học viện Công nghệ Bưu chính Viễn thông"   # thuộc tính lớp
    so_luong = 0                                         # thuộc tính lớp

    def __init__(self, ma_sv: str, ho_ten: str) -> None:
        self.ma_sv = ma_sv             # thuộc tính thể hiện
        self.ho_ten = ho_ten           # thuộc tính thể hiện
        SinhVien.so_luong += 1         # cập nhật qua tên lớp


an = SinhVien("B24DCCN001", "Nguyễn Văn An")
binh = SinhVien("B24DCCN002", "Trần Thị Bình")

print(SinhVien.so_luong)           # truy cập qua tên lớp
print(an.so_luong, binh.so_luong)  # hoặc qua đối tượng bất kỳ
print(an.truong)
an.truong = "PTIT"                 # tạo thuộc tính thể hiện cho riêng an
print(an.truong)
print(binh.truong)                 # binh vẫn thấy thuộc tính lớp

SinhVien.truong = "PTIT"           # sửa thuộc tính lớp: mọi đối tượng thấy
print(binh.truong)
