from lop_hoc import LopHoc
from sinh_vien import SinhVien

lop = LopHoc("D24CQCN01-B")
lop.them(SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 7.5, 9.0]))
lop.them(SinhVien("B24DCCN002", "Trần Thị Bình", [6.5, 7.0]))
lop.luu("lop_hoc.json")

lop_moi = LopHoc.nap("lop_hoc.json")       # tạo lại toàn bộ đối tượng
print(lop_moi.ten_lop, len(lop_moi.ds_sv))
sv = lop_moi.tim("B24DCCN001")
print(sv.ho_ten, sv.diem, sv.xep_loai())
print(sv is lop.tim("B24DCCN001"))
