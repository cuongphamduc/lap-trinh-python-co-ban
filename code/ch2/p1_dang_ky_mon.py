# Kiểm tra một yêu cầu đăng ký môn học
SO_MON_TOI_DA = 4

mon_mo_lop = ["Giải tích 1", "Tin học cơ sở", "Tiếng Anh 1",
              "Vật lý 1", "Triết học Mác - Lênin"]
mon_da_dang_ky = ["Giải tích 1", "Tin học cơ sở", "Tiếng Anh 1"]

mon = input("Tên môn muốn đăng ký: ").strip()

if mon not in mon_mo_lop:
    print(f"Học kỳ này không mở lớp môn '{mon}'.")
elif mon in mon_da_dang_ky:
    print(f"Bạn đã đăng ký môn '{mon}' rồi.")
elif len(mon_da_dang_ky) >= SO_MON_TOI_DA:
    print("Bạn đã đăng ký đủ số môn tối đa.")
else:
    print(f"Đăng ký thành công môn '{mon}'.")
