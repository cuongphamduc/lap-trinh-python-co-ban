def tinh_diem_hp(chuyen_can, giua_ky, cuoi_ky):
    return 0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky


print(tinh_diem_hp(chuyen_can=9, 7.5, 8))
