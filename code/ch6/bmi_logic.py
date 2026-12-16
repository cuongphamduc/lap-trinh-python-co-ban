"""Phần tính toán của máy tính BMI – không phụ thuộc giao diện."""


def tinh_bmi(can_nang_kg: float, chieu_cao_m: float) -> float:
    """Trả về chỉ số BMI = cân nặng / (chiều cao bình phương)."""
    if can_nang_kg <= 0 or chieu_cao_m <= 0:
        raise ValueError("Cân nặng và chiều cao phải là số dương")
    return can_nang_kg / chieu_cao_m**2


def phan_loai(bmi: float) -> str:
    """Phân loại thể trạng người trưởng thành theo ngưỡng của WHO."""
    if bmi < 18.5:
        return "Thiếu cân"
    if bmi < 25:
        return "Bình thường"
    if bmi < 30:
        return "Thừa cân"
    return "Béo phì"
