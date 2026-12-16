# Giống p1_tich_luy.py, thêm lệnh print để theo dõi biến qua từng vòng lặp
diem_lop = [7.5, 3.0, 9.0, 6.5, 4.5]

tong = 0
so_dat = 0
cao_nhat = diem_lop[0]

print(f"{'Vòng':<6}{'diem':>6}{'tong':>7}{'so_dat':>8}{'cao_nhat':>10}")
for vong, diem in enumerate(diem_lop, start=1):
    tong += diem
    if diem >= 4.0:
        so_dat += 1
    if diem > cao_nhat:
        cao_nhat = diem
    print(f"{vong:<6}{diem:>6}{tong:>7}{so_dat:>8}{cao_nhat:>10}")
