lop = [
    ("Dung", "D24CN02", 8.5),
    ("An", "D24CN01", 7.0),
    ("Cường", "D24CN01", 9.0),
    ("Bình", "D24CN02", 8.5),
    ("Huy", "D24CN01", 7.0),
]

# Điểm giảm dần; nếu bằng điểm thì tên tăng dần
xep_hang = sorted(lop, key=lambda sv: (-sv[2], sv[0]))
for hang, (ten, ma_lop, diem) in enumerate(xep_hang, start=1):
    print(f"{hang}. {ten:<6} {ma_lop}  {diem}")

thu_khoa = max(lop, key=lambda sv: sv[2])
ten_ngan_nhat = min(lop, key=lambda sv: len(sv[0]))
tong_cn01 = sum(sv[2] for sv in lop if sv[1] == "D24CN01")
print("Thủ khoa:", thu_khoa[0])
print("Tên ngắn nhất:", ten_ngan_nhat[0])
print("Tổng điểm lớp D24CN01:", tong_cn01)
