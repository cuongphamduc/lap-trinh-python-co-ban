mon_da_dang_ky = ["Giải tích 1", "Tin học cơ sở", "Tiếng Anh 1"]

print(mon_da_dang_ky)
print("Số môn đã đăng ký:", len(mon_da_dang_ky))
print("Môn đầu tiên:", mon_da_dang_ky[0])

mon = "Tin học cơ sở"
if mon in mon_da_dang_ky:
    print(f"Bạn đã đăng ký môn {mon}.")

mon = "Vật lý 1"
if mon not in mon_da_dang_ky:
    print(f"Bạn chưa đăng ký môn {mon}.")
