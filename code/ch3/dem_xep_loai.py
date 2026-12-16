xep_loai = ["Khá", "Giỏi", "Khá", "Trung bình", "Khá", "Giỏi", "Yếu"]

dem = {}
for loai in xep_loai:
    dem[loai] = dem.get(loai, 0) + 1

print(dem)
for loai, so_luong in dem.items():
    print(f"{loai:<11}{'#' * so_luong} ({so_luong})")
