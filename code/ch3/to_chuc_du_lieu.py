import json

sinh_vien = [
    {"ma_sv": "B24DCCN001", "ho_ten": "Nguyễn Văn An",
     "lop": "CN01", "diem": 8.5},
    {"ma_sv": "B24DCCN002", "ho_ten": "Trần Thị Bình",
     "lop": "CN02", "diem": 6.0},
    {"ma_sv": "B24DCCN003", "ho_ten": "Lê Minh Cường",
     "lop": "CN01", "diem": 9.0},
    {"ma_sv": "B24DCCN004", "ho_ten": "Phạm Thu Dung",
     "lop": "CN02", "diem": 4.5},
]

# 1. Lọc và sắp xếp
dat = [sv["ho_ten"] for sv in sinh_vien if sv["diem"] >= 5]
print("Đạt:", dat)
cao_nhat = max(sinh_vien, key=lambda sv: sv["diem"])
print("Cao nhất:", cao_nhat["ho_ten"], cao_nhat["diem"])

# 2. Lập chỉ mục theo mã sinh viên để tra cứu nhanh
theo_ma = {sv["ma_sv"]: sv for sv in sinh_vien}
print(theo_ma["B24DCCN003"]["ho_ten"])

# 3. Gom nhóm theo lớp: từ điển của các danh sách
theo_lop = {}
for sv in sinh_vien:
    theo_lop.setdefault(sv["lop"], []).append(sv["diem"])
print(theo_lop)
print({lop: sum(ds) / len(ds) for lop, ds in theo_lop.items()})

# 4. Chuyển từ "theo hàng" sang "theo cột"
cot = {khoa: [sv[khoa] for sv in sinh_vien] for khoa in ("lop", "diem")}
print(cot)

# 5. Chuyển sang chuỗi JSON
print(json.dumps(sinh_vien[0], ensure_ascii=False, indent=2))
