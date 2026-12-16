# Sau bao nhiêu năm thì số tiền gửi tiết kiệm tăng gấp đôi?
LAI_SUAT = 0.06             # 6%/năm (số liệu giả định)

tien_goc = 10_000_000
so_du = tien_goc
so_nam = 0

while so_du < 2 * tien_goc:
    so_du = so_du * (1 + LAI_SUAT)
    so_nam += 1
    print(f"Sau năm thứ {so_nam:>2}: {so_du:>14,.0f} đồng")

print(f"Cần {so_nam} năm để số tiền tăng gấp đôi.")
