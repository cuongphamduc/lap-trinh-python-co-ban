import csv

with open("bang_diem.csv", encoding="utf-8", newline="") as tep:
    for hang in csv.DictReader(tep):
        cuoi_ky = float(hang["cuoi_ky"])  # đổi chuỗi thành số
        print(f"{hang['ho_ten']:<15} cuối kỳ: {cuoi_ky}")
