class SinhVienLoi:
    def __init__(self, ho_ten: str, diem: list[float] = []):   # SAI
        self.ho_ten = ho_ten
        self.diem = diem


an = SinhVienLoi("Nguyễn Văn An")
binh = SinhVienLoi("Trần Thị Bình")
an.diem.append(9.0)

print(binh.diem)                   # Bình chưa hề có điểm!
print(an.diem is binh.diem)
