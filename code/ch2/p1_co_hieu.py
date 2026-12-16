# Nhập điểm cho đến khi người dùng gõ "q", rồi tính điểm trung bình
tong = 0
so_luong = 0
dang_nhap = True

while dang_nhap:
    du_lieu = input("Nhập điểm (gõ q để kết thúc): ").strip().lower()
    if du_lieu == "q":
        dang_nhap = False
    else:
        tong += float(du_lieu)
        so_luong += 1

if so_luong > 0:
    print(f"Đã nhập {so_luong} điểm, trung bình {tong / so_luong:.2f}")
else:
    print("Chưa nhập điểm nào.")
