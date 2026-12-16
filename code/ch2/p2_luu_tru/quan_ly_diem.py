"""Nạp bảng điểm từ CSV, tính điểm học phần và lưu kết quả ra JSON."""

import csv
import json
from pathlib import Path


def tinh_diem_hp(
    chuyen_can: float, giua_ky: float, cuoi_ky: float
) -> float:
    return round(0.1 * chuyen_can + 0.3 * giua_ky + 0.6 * cuoi_ky, 1)


def nap_bang_diem(ten_tep: str) -> list[dict]:
    """Đọc tệp CSV, trả về danh sách sinh viên (mỗi người một từ điển)."""
    ds_sv = []
    with open(ten_tep, encoding="utf-8", newline="") as tep:
        for so_dong, hang in enumerate(csv.DictReader(tep), start=2):
            try:
                diem = tinh_diem_hp(
                    float(hang["chuyen_can"]),
                    float(hang["giua_ky"]),
                    float(hang["cuoi_ky"]),
                )
            except ValueError as loi:
                print(f"Bỏ qua dòng {so_dong} ({hang['ho_ten']}): {loi}")
                continue
            ds_sv.append({
                "ma_sv": hang["ma_sv"],
                "ho_ten": hang["ho_ten"],
                "diem_hp": diem,
                "dat": diem >= 4.0,
            })
    return ds_sv


def luu_ket_qua(ds_sv: list[dict], ten_tep: str) -> None:
    with open(ten_tep, "w", encoding="utf-8") as tep:
        json.dump(ds_sv, tep, ensure_ascii=False, indent=2)


def main() -> None:
    try:
        ds_sv = nap_bang_diem("lop_d25.csv")
    except FileNotFoundError:
        print("Không tìm thấy tệp lop_d25.csv")
        return
    for sv in ds_sv:
        ket_qua = "Đạt" if sv["dat"] else "Học lại"
        print(f"{sv['ma_sv']}  {sv['ho_ten']:<16} {sv['diem_hp']:>4}"
              f"  {ket_qua}")
    luu_ket_qua(ds_sv, "ket_qua.json")
    kich_thuoc = Path("ket_qua.json").stat().st_size
    print(f"Đã lưu {len(ds_sv)} sinh viên vào ket_qua.json")
    print(f"Kích thước tệp: {kich_thuoc} byte")


if __name__ == "__main__":
    main()
