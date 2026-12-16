from nhan_su import GiangVien, Nguoi, SinhVien

an = SinhVien("Nguyễn Văn An", 2006, "B24DCCN001")
co_lan = GiangVien("Đỗ Thị Lan", 1985, "Khoa học máy tính")

print(an.ho_ten, an.tuoi(2026))    # thuộc tính, phương thức thừa hưởng
print(co_lan.tuoi(2026))
print(an.diem_tb())                # phương thức riêng của SinhVien
print(an)                          # __repr__ thừa hưởng từ Nguoi
print(co_lan)
ai_do = Nguoi("Vũ Đức Khoa", 1990)
for nguoi in (ai_do, an, co_lan):
    print(nguoi.gioi_thieu())
print(isinstance(an, SinhVien), isinstance(an, Nguoi))
print(isinstance(an, GiangVien), isinstance(ai_do, SinhVien))
print(issubclass(SinhVien, Nguoi), issubclass(Nguoi, SinhVien))
print(type(an) is Nguoi)           # type() chỉ xét đúng lớp của đối tượng
print(issubclass(Nguoi, object), isinstance(3, object))
