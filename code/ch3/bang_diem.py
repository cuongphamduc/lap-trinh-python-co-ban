bang_diem = [
    [8.0, 7.5, 9.0],
    [6.5, 8.0, 7.0],
    [9.5, 9.0, 10.0],
]
ten = ["An", "Bình", "Cường"]

for i, hang in enumerate(bang_diem):
    tong = 0
    for d in hang:
        tong += d
    print(f"{ten[i]:<6} TB = {tong / len(hang):.2f}")

# Điểm trung bình của bài kiểm tra thứ nhất (cột 0)
cot_0 = [hang[0] for hang in bang_diem]
print("Cột 0:", cot_0, "TB =", sum(cot_0) / len(cot_0))
