binh_phuong = lambda x: x ** 2           # tương đương def binh_phuong(x)
print(binh_phuong(5))

ds_ten = ["Phương", "An", "Thành", "Mai", "Quỳnh Anh"]
print(sorted(ds_ten, key=len))           # sắp xếp theo độ dài tên

# Mỗi sinh viên là một bộ (họ tên, điểm)
ds_sv = [("An", 7.5), ("Bình", 9.0), ("Cường", 6.0), ("Dung", 8.0)]
print(sorted(ds_sv, key=lambda sv: sv[1], reverse=True))

thu_khoa = max(ds_sv, key=lambda sv: sv[1])
print("Thủ khoa:", thu_khoa[0], "-", thu_khoa[1])

ds_diem = [7.5, 9.0, 3.5, 6.0]
print(list(map(lambda d: d + 0.5, ds_diem)))
print(list(filter(lambda d: d >= 5, ds_diem)))
