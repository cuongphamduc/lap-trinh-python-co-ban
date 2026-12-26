# Quy đổi điểm học phần sang điểm chữ
diem = float(input("Nhập điểm tổng kết (0-10): "))

if diem < 0 or diem > 10:
    print("Điểm không hợp lệ: phải nằm trong khoảng từ 0 đến 10.")
else:
    if diem >= 8.5:
        diem_chu = "A"
    elif diem >= 7.0:
        diem_chu = "B"
    elif diem >= 5.5:
        diem_chu = "C"
    elif diem >= 4.0:
        diem_chu = "D"
    else:
        diem_chu = "F"

    ket_qua = "Đạt" if diem >= 4.0 else "Không đạt"
    print(f"Điểm {diem:.1f} - điểm chữ {diem_chu} - {ket_qua}")
