ho_ten = ["An", "Bình", "Cường", "Dung", "Giang"]
diem = [7.5, 8.0, 3.5, 9.0, 2.0]

for i in range(len(diem)):
    print("Đang xét:", ho_ten[i])
    if diem[i] < 4.0:
        print(f"Tìm thấy: {ho_ten[i]} chưa đạt ({diem[i]} điểm)")
        break

print("Kết thúc tìm kiếm.")
