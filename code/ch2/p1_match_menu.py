print("1. Xem điểm    2. Đăng ký môn    3. Xem lịch thi    Q. Thoát")
lua_chon = input("Bạn chọn: ").strip().lower()

match lua_chon:
    case "1":
        print("Đang mở bảng điểm...")
    case "2":
        print("Đang mở trang đăng ký môn học...")
    case "3":
        print("Đang mở lịch thi...")
    case "q" | "thoát" | "thoat":
        print("Tạm biệt!")
    case _:
        print(f"Không có chức năng '{lua_chon}'. Hãy chọn lại.")
