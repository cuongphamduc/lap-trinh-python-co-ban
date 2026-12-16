diem = float(input("Nhập điểm (0-10): "))
while diem < 0 or diem > 10:
    print("Điểm không hợp lệ, vui lòng nhập lại.")
    diem = float(input("Nhập điểm (0-10): "))

print(f"Đã ghi nhận điểm {diem}")
