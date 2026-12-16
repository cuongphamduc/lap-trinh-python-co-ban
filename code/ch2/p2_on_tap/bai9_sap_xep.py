ds_sv = [
    ("Cường", 8.0), ("An", 9.0), ("Dung", 6.5),
    ("Bình", 9.0), ("Giang", 7.5),
]

# Điểm giảm dần; cùng điểm thì theo tên tăng dần
xep_hang = sorted(ds_sv, key=lambda sv: (-sv[1], sv[0]))
for thu_tu, sv in enumerate(xep_hang[:3], start=1):
    print(f"{thu_tu}. {sv[0]:<6} {sv[1]}")
