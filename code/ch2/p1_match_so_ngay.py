thang = int(input("Tháng (1-12): "))
nam = int(input("Năm: "))

nam_nhuan = (nam % 4 == 0 and nam % 100 != 0) or nam % 400 == 0

match thang:
    case 1 | 3 | 5 | 7 | 8 | 10 | 12:
        so_ngay = 31
    case 4 | 6 | 9 | 11:
        so_ngay = 30
    case 2 if nam_nhuan:
        so_ngay = 29
    case 2:
        so_ngay = 28
    case _:
        so_ngay = None

if so_ngay is None:
    print("Tháng không hợp lệ.")
else:
    print(f"Tháng {thang}/{nam} có {so_ngay} ngày.")
