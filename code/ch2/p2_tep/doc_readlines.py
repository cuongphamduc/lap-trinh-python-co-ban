with open("ghi_chu.txt", encoding="utf-8") as tep:
    cac_dong = tep.readlines()

print(cac_dong)
print("Số dòng:", len(cac_dong))

with open("ghi_chu.txt", encoding="utf-8") as tep:
    dong_dau = tep.readline()
    dong_hai = tep.readline()

print(repr(dong_dau))
print(repr(dong_hai))
