sv1 = {"ma_sv": "B24DCCN001", "ho_ten": "Nguyễn Văn An",
       "diem": [8.0, 7.5, 9.0]}
sv2 = {"ma_sv": "B24DCCN002", "ho_ten": "Trần Thị Bình",
       "diem_so": [6.5, 7.0]}            # gõ nhầm khoá "diem"


def diem_tb(sv):
    """Tính điểm trung bình của một sinh viên (lưu bằng từ điển)."""
    return sum(sv["diem"]) / len(sv["diem"])


print(f"{sv1['ho_ten']}: {diem_tb(sv1):.2f}")
print(f"{sv2['ho_ten']}: {diem_tb(sv2):.2f}")
