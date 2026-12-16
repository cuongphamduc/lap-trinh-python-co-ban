def tinh_diem_hp(chuyen_can, giua_ky, cuoi_ky):
    return 0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky


# 1. Đối số vị trí: gán cho tham số theo đúng thứ tự
print(f"{tinh_diem_hp(9, 7.5, 8):.2f}")

# 2. Đổi nhầm thứ tự: chương trình vẫn chạy nhưng kết quả sai
print(f"{tinh_diem_hp(8, 7.5, 9):.2f}")

# 3. Đối số từ khoá: ghi rõ tên tham số, thứ tự không còn quan trọng
print(f"{tinh_diem_hp(cuoi_ky=8, chuyen_can=9, giua_ky=7.5):.2f}")

# 4. Kết hợp: đối số vị trí viết trước, đối số từ khoá viết sau
print(f"{tinh_diem_hp(9, cuoi_ky=8, giua_ky=7.5):.2f}")
