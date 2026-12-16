import csv

ket_qua = [
    {"ma_sv": "B25DCCN001", "ho_ten": "Nguyễn Văn An", "diem": 7.9},
    {"ma_sv": "B25DCCN002", "ho_ten": "Trần Thị Bình", "diem": 7.1},
    {"ma_sv": "B25DCCN003", "ho_ten": "Lê Minh Cường", "diem": 9.2,
     "ghi_chu": "Giỏi, chăm chỉ"},
]

cot = ["ma_sv", "ho_ten", "diem", "ghi_chu"]
with open("ket_qua.csv", "w", encoding="utf-8", newline="") as tep:
    ghi = csv.DictWriter(tep, fieldnames=cot, restval="")
    ghi.writeheader()                     # ghi hàng tiêu đề
    ghi.writerows(ket_qua)

print("Đã ghi", len(ket_qua), "hàng")
