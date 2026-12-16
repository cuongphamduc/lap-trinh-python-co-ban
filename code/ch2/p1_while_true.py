while True:
    diem = float(input("Nhập điểm (0-10): "))
    if 0 <= diem <= 10:
        break
    print("Điểm không hợp lệ, vui lòng nhập lại.")

print(f"Đã ghi nhận điểm {diem}")
