with open("ghi_chu.txt", encoding="utf-8") as tep:
    for so_dong, dong in enumerate(tep, start=1):
        dong = dong.rstrip("\n")          # bỏ ký tự xuống dòng ở cuối
        print(f"{so_dong}: {dong}")
