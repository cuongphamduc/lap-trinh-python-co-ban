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


def thong_ke(ds_diem):
    trung_binh = sum(ds_diem) / len(ds_diem)
    return min(ds_diem), max(ds_diem), trung_binh


print(xep_loai(9.0), xep_loai(7.2), xep_loai(3.5))
print(thong_ke([7.5, 9.0, 6.0, 8.5]))
thap, cao, tb = thong_ke([7.5, 9.0, 6.0, 8.5])
print(f"Thấp nhất: {thap}, cao nhất: {cao}, trung bình: {tb:.2f}")
