diem = 7.8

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

print(f"Điểm {diem} điểm chữ {diem_chu}")
