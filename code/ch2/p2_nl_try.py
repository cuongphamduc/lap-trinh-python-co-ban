chuoi = input("Nhập số tín chỉ: ")
try:
    so_tc = int(chuoi)
    print("Học phí:", so_tc * 650000, "đồng")
except ValueError:
    print(f"'{chuoi}' không phải là một số nguyên.")
print("Chương trình vẫn chạy tiếp.")
