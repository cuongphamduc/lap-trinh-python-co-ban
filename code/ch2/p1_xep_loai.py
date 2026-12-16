# Xếp loại điểm học phần theo thang điểm chữ
diem = float(input("Nhập điểm tổng kết (0-10): "))

if diem < 0 or diem > 10:
    print("Điểm không hợp lệ: phải nằm trong khoảng từ 0 đến 10.")
else:
    if diem >= 8.5:
        xep_loai = "A"
    elif diem >= 7.0:
        xep_loai = "B"
    elif diem >= 5.5:
        xep_loai = "C"
    elif diem >= 4.0:
        xep_loai = "D"
    else:
        xep_loai = "F"

    ket_qua = "Đạt" if diem >= 4.0 else "Không đạt"
    print(f"Điểm {diem:.1f} - xếp loại {xep_loai} - {ket_qua}")
