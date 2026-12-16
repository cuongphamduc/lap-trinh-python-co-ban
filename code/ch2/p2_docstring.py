def tinh_diem_hp(
    chuyen_can: float, giua_ky: float, cuoi_ky: float
) -> float:
    """Tính điểm học phần theo thang 10.

    Điểm học phần = 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ.
    Kết quả được làm tròn đến một chữ số thập phân.
    """
    diem = 0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky
    return round(diem, 1)


def xep_loai(diem: float) -> str:
    """Trả về xếp loại (Đạt/Không đạt) của một điểm học phần."""
    return "Đạt" if diem >= 4.0 else "Không đạt"


help(tinh_diem_hp)
