def dem_dong(ten_tep: str) -> None:
    print(f"--- Mở {ten_tep}")
    try:
        tep = open(ten_tep, encoding="utf-8")
    except FileNotFoundError:
        print("Không tìm thấy tệp.")                # có lỗi
    else:
        so_dong = len(tep.readlines())              # không có lỗi
        tep.close()
        print(f"Tệp có {so_dong} dòng.")
    finally:
        print("Kết thúc xử lý.")                    # luôn luôn chạy


dem_dong("p2_tep/diem.txt")
dem_dong("p2_tep/khong_co.txt")
