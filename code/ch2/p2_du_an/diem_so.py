"""Các hàm xử lý điểm số của sinh viên."""

DIEM_DAT = 4.0


def tinh_diem_hp(
    chuyen_can: float, giua_ky: float, cuoi_ky: float
) -> float:
    """Tính điểm học phần: 10% chuyên cần + 30% giữa kỳ + 60% cuối kỳ."""
    return round(0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky, 1)


def xep_loai(diem: float) -> str:
    """Xếp loại học lực theo thang điểm 10."""
    if diem >= 9.0:
        return "Xuất sắc"
    if diem >= 8.0:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    if diem >= DIEM_DAT:
        return "Yếu"
    return "Kém"


def trung_binh(ds_diem: list[float]) -> float:
    """Trả về trung bình cộng của một danh sách điểm."""
    return sum(ds_diem) / len(ds_diem)


if __name__ == "__main__":
    # Phần chạy thử: chỉ thực hiện khi chạy trực tiếp tệp này
    print("Chạy thử module diem_so")
    print(tinh_diem_hp(9, 8, 8))
    print(xep_loai(8.0))
    print(trung_binh([8.0, 6.5, 9.0]))
