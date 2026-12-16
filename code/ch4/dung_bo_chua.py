from lop_hoc import LopHoc
from sinh_vien import SinhVien

lop = LopHoc("D24CQCN01-B")
lop.them(SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 7.5, 9.0]))
lop.them(SinhVien("B24DCCN002", "Trần Thị Bình", [6.5, 7.0]))
lop.them(SinhVien("B24DCCN003", "Lê Hoàng Dũng", [9.0, 9.5]))

print(lop)
print(len(lop))
print("B24DCCN002" in lop, "B24DCCN009" in lop)
print(lop[0].ho_ten, "|", lop[-1].ho_ten)
for sv in lop:
    print(" -", sv.ho_ten)
print([sv.ma_sv for sv in lop if sv.diem_tb() >= 8])
