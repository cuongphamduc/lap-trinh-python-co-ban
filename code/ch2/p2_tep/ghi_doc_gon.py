with open("ghi_chu.txt", "w", encoding="utf-8") as tep:
    tep.write("Lịch học tuần 1\n")
    tep.write("Thứ Hai: Lập trình Python\n")
    tep.write("Thứ Tư: Toán rời rạc\n")

with open("ghi_chu.txt", encoding="utf-8") as tep:
    noi_dung = tep.read()                 # đọc cả tệp thành một chuỗi
print(len(noi_dung), "ký tự")

with open("ghi_chu.txt", encoding="utf-8") as tep:
    for so_dong, dong in enumerate(tep, start=1):
        dong = dong.rstrip("\n")          # bỏ ký tự xuống dòng ở cuối
        print(f"{so_dong}: {dong}")
