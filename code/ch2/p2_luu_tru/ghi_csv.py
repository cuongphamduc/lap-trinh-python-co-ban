import csv

bang_diem = [
    ["B25DCCN001", "Nguyễn Văn An", 9, 7.5, 8],
    ["B25DCCN002", "Trần Thị Bình", 10, 6, 7],
    ["B25DCCN003", "Lê Minh Cường", 8, 9, 9.5],
]

with open("bang_diem.csv", "w", encoding="utf-8", newline="") as tep:
    ghi = csv.writer(tep)
    ghi.writerow(["ma_sv", "ho_ten", "chuyen_can", "giua_ky", "cuoi_ky"])
    ghi.writerows(bang_diem)

print("Đã ghi", len(bang_diem), "sinh viên")
