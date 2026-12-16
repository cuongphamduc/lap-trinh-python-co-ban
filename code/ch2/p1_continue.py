du_lieu_diem = [7.5, -1, 8.0, 12, 6.5]

tong = 0
so_hop_le = 0
for diem in du_lieu_diem:
    if diem < 0 or diem > 10:
        print(f"Bỏ qua giá trị không hợp lệ: {diem}")
        continue
    tong += diem
    so_hop_le += 1

print(f"Trung bình của {so_hop_le} điểm hợp lệ: {tong / so_hop_le:.2f}")
