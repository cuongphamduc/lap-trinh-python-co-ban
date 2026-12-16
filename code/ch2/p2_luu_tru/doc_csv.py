import csv

with open("bang_diem.csv", encoding="utf-8", newline="") as tep:
    doc = csv.reader(tep)
    tieu_de = next(doc)                   # dòng đầu là tên các cột
    print(tieu_de)
    for hang in doc:
        print(hang)
