tep = open("ghi_chu.txt", encoding="utf-8")
print(tep.closed)
tep.close()
print(tep.closed)

with open("ghi_chu.txt", encoding="utf-8") as tep:
    dong_dau = tep.readline()
    print(tep.closed)        # còn trong khối with: tệp đang mở
print(tep.closed)            # ra khỏi khối with: tệp đã tự đóng
