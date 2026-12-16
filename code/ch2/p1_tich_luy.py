diem_lop = [7.5, 3.0, 9.0, 6.5, 4.5]

tong = 0
so_dat = 0
cao_nhat = diem_lop[0]

for diem in diem_lop:
    tong += diem
    if diem >= 4.0:
        so_dat += 1
    if diem > cao_nhat:
        cao_nhat = diem

print(f"Điểm trung bình: {tong / len(diem_lop):.2f}")
print(f"Số sinh viên đạt: {so_dat}/{len(diem_lop)}")
print(f"Điểm cao nhất: {cao_nhat}")
