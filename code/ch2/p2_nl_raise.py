def tinh_diem_hp(
    chuyen_can: float, giua_ky: float, cuoi_ky: float
) -> float:
    for diem in [chuyen_can, giua_ky, cuoi_ky]:
        if not 0 <= diem <= 10:
            raise ValueError(f"Điểm phải thuộc [0, 10], nhận được {diem}")
    return 0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky


print(f"{tinh_diem_hp(9, 7.5, 8):.2f}")

try:
    print(tinh_diem_hp(9, 75, 8))        # gõ nhầm 7.5 thành 75
except ValueError as loi:
    print("Không tính được:", loi)

print(tinh_diem_hp(9, 7.5, -8))          # không bắt: chương trình dừng
