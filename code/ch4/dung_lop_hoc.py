from lop_hoc import LopHoc
from sinh_vien import SinhVien

lop = LopHoc("D24CQCN01-B")
lop.them(SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 7.5, 9.0]))
lop.them(SinhVien("B24DCCN002", "Trần Thị Bình", [6.5, 7.0, 5.0]))
lop.them(SinhVien("B24DCCN003", "Lê Hoàng Dũng", [9.0, 9.5, 8.5]))

lop.tim("B24DCCN002").them_diem(9.5)       # sửa qua đối tượng tìm được
for hang, sv in enumerate(lop.xep_hang(), start=1):
    print(f"{hang}. {sv.ho_ten:15} {sv.diem_tb():.2f}")
print(lop.thong_ke())

try:
    lop.them(SinhVien("B24DCCN001", "Vũ Đức Khoa"))
except ValueError as loi:
    print("Lỗi:", loi)
print(lop.xoa("B24DCCN009"))
