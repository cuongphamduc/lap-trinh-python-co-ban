diem = 9.0

if diem >= 4.0:
    diem_chu = "D"
elif diem >= 5.5:
    diem_chu = "C"
elif diem >= 7.0:
    diem_chu = "B"
elif diem >= 8.5:
    diem_chu = "A"
else:
    diem_chu = "F"

print(f"Điểm {diem} điểm chữ {diem_chu}")
