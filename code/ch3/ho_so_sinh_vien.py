sinh_vien = {
    "B24DCCN001": {
        "ho_ten": "Nguyễn Văn An",
        "lop": "D24CQCN01-B",
        "diem": {"Python": 8.5, "Giải tích": 7.0},
    },
    "B24DCCN002": {
        "ho_ten": "Trần Thị Bình",
        "lop": "D24CQCN01-B",
        "diem": {"Python": 9.0, "Giải tích": 8.0, "Vật lý": 6.5},
    },
}

print(sinh_vien["B24DCCN001"]["ho_ten"])
print(sinh_vien["B24DCCN002"]["diem"]["Python"])

# Thêm điểm một môn cho sinh viên thứ nhất
sinh_vien["B24DCCN001"]["diem"]["Vật lý"] = 7.5

for ma_sv, ho_so in sinh_vien.items():
    cac_diem = ho_so["diem"].values()
    diem_tb = sum(cac_diem) / len(cac_diem)
    print(f"{ma_sv} | {ho_so['ho_ten']:<15} | TB {diem_tb:.2f}")
