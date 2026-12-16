import json

sinh_vien = {
    "ma_sv": "B25DCCN001",
    "ho_ten": "Nguyễn Văn An",
    "nam_sinh": 2007,
    "diem": [8.5, 7.0, 9.0],
    "da_tot_nghiep": False,
    "ghi_chu": None,
}

with open("sinh_vien.json", "w", encoding="utf-8") as tep:
    json.dump(sinh_vien, tep, ensure_ascii=False, indent=4)

print("Đã lưu sinh_vien.json")
