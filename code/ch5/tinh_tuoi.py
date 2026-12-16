"""Tính tuổi và số ngày còn lại đến một sự kiện."""
from datetime import date

THU = ["Thứ Hai", "Thứ Ba", "Thứ Tư", "Thứ Năm", "Thứ Sáu", "Thứ Bảy",
       "Chủ nhật"]


def tinh_tuoi(ngay_sinh: date, hom_nay: date) -> int:
    """Trả về số tuổi tròn (đã qua sinh nhật mới được tính thêm 1)."""
    tuoi = hom_nay.year - ngay_sinh.year
    if (hom_nay.month, hom_nay.day) < (ngay_sinh.month, ngay_sinh.day):
        tuoi -= 1                       # năm nay chưa tới sinh nhật
    return tuoi


def so_ngay_toi(su_kien: date, hom_nay: date) -> int:
    """Số ngày từ hom_nay đến su_kien (âm nếu sự kiện đã qua)."""
    return (su_kien - hom_nay).days


hom_nay = date(2026, 11, 24)            # thay bằng date.today() khi dùng thật
ngay_sinh = date.strptime("15/12/2007", "%d/%m/%Y")
ngay_thi = date(2027, 1, 11)

print(f"Hôm nay: {THU[hom_nay.weekday()]}, {hom_nay:%d/%m/%Y}")
print(f"Tuổi: {tinh_tuoi(ngay_sinh, hom_nay)}")
print(f"Còn {so_ngay_toi(ngay_thi, hom_nay)} ngày nữa đến kỳ thi "
      f"({THU[ngay_thi.weekday()]}, {ngay_thi:%d/%m/%Y})")
