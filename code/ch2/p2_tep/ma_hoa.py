with open("loi_chao.txt", "w", encoding="utf-8") as tep:
    tep.write("Xin chào Việt Nam")

with open("loi_chao.txt", encoding="utf-8") as tep:
    print(tep.read())                     # đọc đúng bảng mã

with open("loi_chao.txt", encoding="cp1252") as tep:
    print(tep.read())                     # đọc sai bảng mã

with open("loi_chao.txt", "rb") as tep:   # đọc nhị phân: xem các byte thật
    print(tep.read())
