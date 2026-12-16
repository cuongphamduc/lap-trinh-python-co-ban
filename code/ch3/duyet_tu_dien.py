diem = {"An": 8.5, "Bình": 6.0, "Cường": 9.0, "Dung": 4.5}

for ten in diem:                      # duyệt khoá
    print(ten, end=" ")
print()

print("Điểm cao nhất:", max(diem.values()))

for ten, d in diem.items():           # duyệt cặp khoá - giá trị
    if d < 5:
        print(f"{ten} cần thi lại (điểm {d})")

diem["Huy"] = 7.5
print(list(diem.keys()))
