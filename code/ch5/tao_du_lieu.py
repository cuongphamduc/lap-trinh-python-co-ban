"""Sinh tệp dữ liệu hư cấu diem_sinh_vien.csv dùng cho các ví dụ chương 5."""
import csv

import numpy as np

HO_TEN = [
    "Nguyễn Minh An", "Lê Thanh Bình", "Phạm Thuỳ Chi", "Hoàng Văn Dũng",
    "Nguyễn Tiến Đạt", "Vũ Hương Giang", "Đặng Thu Hà", "Dương Trung Hiếu",
    "Bùi Đức Hùng", "Lê Thu Hương", "Đỗ Quốc Khánh", "Phạm Trung Kiên",
    "Ngô Ngọc Lan", "Lý Khánh Linh", "Dương Hải Long", "Hoàng Khánh Ly",
    "Lý Thị Mai", "Vũ Trà My", "Trần Hoài Nam", "Đặng Thuý Nga",
    "Nguyễn Kim Oanh", "Bùi Tuấn Phong", "Lê Hồng Phúc", "Phạm Anh Quân",
    "Đỗ Như Quỳnh", "Hoàng Thái Sơn", "Ngô Minh Tâm", "Trần Phương Thảo",
    "Dương Đức Thắng", "Vũ Thu Trang", "Đặng Anh Tú", "Bùi Phương Uyên",
    "Lý Hồng Vân", "Đỗ Quốc Việt", "Trần Thanh Xuân", "Ngô Hải Yến",
]

rng = np.random.default_rng(2026)
hang = []
for i, ho_ten in enumerate(HO_TEN):
    lop = f"CN0{i % 3 + 1}"
    gio = int(rng.integers(2, 21))              # giờ tự học mỗi tuần
    vang = int(min(rng.poisson(3.4 - 0.15 * gio), 5))   # số buổi vắng
    nen = 3.9 + 0.27 * gio - 0.4 * vang
    giua_ky = float(np.clip(nen + rng.normal(0.3, 1.0), 0, 10))
    cuoi_ky = float(np.clip(nen + rng.normal(0, 0.8), 0, 10))
    hang.append([f"B24CN{i + 1:03d}", ho_ten, lop, gio, vang,
                 round(giua_ky * 2) / 2, round(cuoi_ky * 2) / 2])

hang[6][5] = ""        # thiếu điểm giữa kỳ
hang[19][5] = ""
hang[27][6] = ""       # vắng thi cuối kỳ

with open("diem_sinh_vien.csv", "w", encoding="utf-8", newline="") as f:
    ghi = csv.writer(f)
    ghi.writerow(["ma_sv", "ho_ten", "lop", "gio_tu_hoc", "vang",
                  "giua_ky", "cuoi_ky"])
    ghi.writerows(hang)
print(f"Đã ghi {len(hang)} dòng vào diem_sinh_vien.csv")
