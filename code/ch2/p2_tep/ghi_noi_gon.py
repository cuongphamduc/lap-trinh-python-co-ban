with open("ghi_chu.txt", "a", encoding="utf-8") as tep:
    tep.write("Thứ Sáu: Tiếng Anh\n")
    print("Thứ Bảy: nghỉ", file=tep)      # print cũng ghi được vào tệp

with open("ghi_chu.txt", encoding="utf-8") as tep:
    cac_dong = tep.readlines()            # danh sách các dòng
print(len(cac_dong), cac_dong[-2:])
