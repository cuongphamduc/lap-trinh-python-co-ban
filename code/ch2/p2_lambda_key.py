ds_ten = ["Phương", "An", "Thành", "Mai", "Quỳnh Anh"]

print(sorted(ds_ten))                       # theo thứ tự từ điển
print(sorted(ds_ten, key=len))              # theo độ dài tên

# Mỗi sinh viên là một bộ (họ tên, điểm)
ds_sv = [("An", 7.5), ("Bình", 9.0), ("Cường", 6.0), ("Dung", 8.0)]

theo_diem = sorted(ds_sv, key=lambda sv: sv[1], reverse=True)
print(theo_diem)

thu_khoa = max(ds_sv, key=lambda sv: sv[1])
print("Thủ khoa:", thu_khoa[0], "-", thu_khoa[1])

thap_nhat = min(ds_sv, key=lambda sv: sv[1])
print("Thấp nhất:", thap_nhat[0], "-", thap_nhat[1])
