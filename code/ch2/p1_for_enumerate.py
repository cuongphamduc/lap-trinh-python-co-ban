danh_sach_lop = ["An", "Bình", "Cường", "Dung"]

# Cách 1: duyệt theo chỉ số
for i in range(len(danh_sach_lop)):
    print(i + 1, danh_sach_lop[i])

# Cách 2: dùng enumerate - gọn và rõ hơn
for stt, ten in enumerate(danh_sach_lop, start=1):
    print(f"{stt}. {ten}")
