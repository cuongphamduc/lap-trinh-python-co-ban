"""Dùng thử lớp KhoSinhVien với dữ liệu nạp từ tệp CSV."""
import csv
from pathlib import Path

from kho_sinh_vien import KhoSinhVien, SinhVien

TEP_CSDL = Path("sinh_vien.db")
TEP_CSDL.unlink(missing_ok=True)        # làm lại từ đầu mỗi lần chạy thử

kho = KhoSinhVien(str(TEP_CSDL))

# Nạp 36 sinh viên từ tệp CSV đã tạo ở mục 5.2.2
with open("ket_qua_tong_ket.csv", encoding="utf-8-sig", newline="") as f:
    ds = [SinhVien(h["ma_sv"], h["ho_ten"], h["lop"],
                   float(h["tong_ket"]) if h["tong_ket"] else None)
          for h in csv.DictReader(f)]
print("Đã thêm:", kho.them_nhieu(ds), "sinh viên")

# Create
kho.them(SinhVien("B24CN037", "Phan Gia Bảo", "CN01"))
try:
    kho.them(SinhVien("B24CN001", "Người Trùng Mã", "CN02", 5.0))
except ValueError as loi:
    print("Lỗi:", loi)

# Read
print(kho.tim_theo_ma("B24CN010"))
print(kho.tim_theo_ma("B24CN999"))
for sv in kho.tim_theo_ten("Nguyễn"):
    print(f"  {sv.ma_sv}  {sv.ho_ten:<16} {sv.lop}  {sv.diem}")
print("Sĩ số lớp CN01:", len(kho.tat_ca("CN01")))

# Update
print("Sửa điểm B24CN037:", kho.cap_nhat_diem("B24CN037", 8.0))
print("Sửa điểm B24CN999:", kho.cap_nhat_diem("B24CN999", 8.0))

# Delete
print("Xoá B24CN002:", kho.xoa("B24CN002"))
print("Xoá lần nữa :", kho.xoa("B24CN002"))

# Thống kê
print(f"{'Lớp':<6}{'Sĩ số':>6}{'Điểm TB':>9}")
for lop, si_so, diem_tb in kho.thong_ke_theo_lop():
    print(f"{lop:<6}{si_so:>6}{diem_tb:>9}")
kho.dong()
