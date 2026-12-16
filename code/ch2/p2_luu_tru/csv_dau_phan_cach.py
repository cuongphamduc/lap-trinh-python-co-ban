import csv

# Ghi tệp dùng dấu chấm phẩy làm dấu phân cách
with open("diem_excel.csv", "w", encoding="utf-8", newline="") as tep:
    ghi = csv.writer(tep, delimiter=";")
    ghi.writerow(["ho_ten", "diem"])
    ghi.writerow(["Nguyễn Văn An", "7,9"])
    ghi.writerow(["Trần Thị Bình", "7,1"])

# Đọc lại: phải khai báo đúng dấu phân cách
with open("diem_excel.csv", encoding="utf-8", newline="") as tep:
    for hang in csv.DictReader(tep, delimiter=";"):
        diem = float(hang["diem"].replace(",", "."))
        print(hang["ho_ten"], diem)

# Nếu quên delimiter, mỗi hàng chỉ được tách ở dấu phẩy
with open("diem_excel.csv", encoding="utf-8", newline="") as tep:
    print(next(csv.reader(tep)))
    print(next(csv.reader(tep)))
