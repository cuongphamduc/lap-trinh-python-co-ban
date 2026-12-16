diem_chu = "B+"

match diem_chu:
    case "A+":
        diem_he_4 = 4.0
    case "A":
        diem_he_4 = 3.7
    case "B+":
        diem_he_4 = 3.5
    case "B":
        diem_he_4 = 3.0
    case "C+":
        diem_he_4 = 2.5
    case "C":
        diem_he_4 = 2.0
    case "D+":
        diem_he_4 = 1.5
    case "D":
        diem_he_4 = 1.0
    case _:
        diem_he_4 = 0.0

print(f"Điểm chữ {diem_chu} tương ứng {diem_he_4} điểm hệ 4")
