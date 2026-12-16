from sinh_vien import SinhVien

ds = [
    SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 7.5, 9.0]),
    SinhVien("B24DCCN002", "Trần Thị Bình", [6.5, 7.0, 5.0]),
    SinhVien("B24DCCN003", "Lê Hoàng Dũng", [9.0, 9.5, 8.5]),
    SinhVien("B24DCCN004", "Phạm Thu Hà", [4.0, 5.5, 5.0]),
]

# Duyệt và in bảng điểm
for sv in ds:
    print(f"{sv.ma_sv}  {sv.ho_ten:15} {sv.diem_tb():5.2f}",
          sv.xep_loai())

# Lọc bằng comprehension
kha_gioi = [sv.ho_ten for sv in ds if sv.diem_tb() >= 7.0]
print("Khá, giỏi:", kha_gioi)

# Sắp xếp theo điểm trung bình giảm dần
xep_hang = sorted(ds, key=lambda sv: sv.diem_tb(), reverse=True)
print("Xếp hạng:", [sv.ho_ten for sv in xep_hang])

# Tìm sinh viên có điểm trung bình cao nhất, tính trung bình cả nhóm
thu_khoa = max(ds, key=lambda sv: sv.diem_tb())
tb_nhom = sum(sv.diem_tb() for sv in ds) / len(ds)
print(f"Thủ khoa: {thu_khoa.ho_ten}; trung bình nhóm: {tb_nhom:.2f}")
