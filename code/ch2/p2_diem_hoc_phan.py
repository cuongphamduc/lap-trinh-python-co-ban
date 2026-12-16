def tinh_diem_hp(chuyen_can, giua_ky, cuoi_ky):
    diem = 0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky
    return diem


diem_an = tinh_diem_hp(9, 7.5, 8)
print(f"An: {diem_an:.2f}")
print(f"Bình: {tinh_diem_hp(10, 6, 7):.2f}")
print(f"Cường: {tinh_diem_hp(8, 9, 9.5):.2f}")
