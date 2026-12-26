def xep_loai(diem):
    if diem >= 9.0:
        return "Xuất sắc"
    if diem >= 8.0:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    if diem >= 4.0:
        return "Yếu"
    return "Kém"


for diem in [9.0, 7.2, 3.5]:
    print(diem, "->", xep_loai(diem))
