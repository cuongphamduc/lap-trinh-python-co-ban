from dac_biet_sv import SinhVien
an = SinhVien("B24DCCN001", "Nguyễn Văn An", 8.17)
binh = SinhVien("B24DCCN002", "Trần Thị Bình", 6.75)

print(an)                          # dùng __str__
print(f"Sinh viên: {an}")          # f-string cũng dùng __str__
print(repr(an))                    # dùng __repr__
print([an, binh])                  # phần tử trong danh sách: __repr__
an_2 = SinhVien("B24DCCN001", "Nguyễn Văn An", 8.17)
dung = SinhVien("B24DCCN003", "Lê Hoàng Dũng", 9.0)

print(an == an_2, an is an_2)      # bằng nhau nhưng là hai đối tượng
print(an == binh, an != binh)
print(an == "B24DCCN001")          # khác kiểu: không bằng
print(binh < an)                   # so theo điểm trung bình
print(sorted([an, binh, dung]))    # sắp xếp không cần key
print(max([an, binh, dung]))
print(an in [binh, an_2])          # toán tử in cũng dựa vào ==
