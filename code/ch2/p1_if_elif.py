diem = 7.8

if diem >= 8.5:
    xep_loai = "A"
elif diem >= 7.0:
    xep_loai = "B"
elif diem >= 5.5:
    xep_loai = "C"
elif diem >= 4.0:
    xep_loai = "D"
else:
    xep_loai = "F"

print(f"Điểm {diem} xếp loại {xep_loai}")
