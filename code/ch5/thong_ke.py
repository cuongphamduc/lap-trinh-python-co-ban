"""Công cụ dòng lệnh: thống kê nhanh một tệp điểm (mỗi dòng một số)."""
import argparse
import statistics
import sys
from pathlib import Path


def doc_diem(tep: Path) -> list[float]:
    """Đọc các số thực trong tệp, bỏ qua dòng trống."""
    noi_dung = tep.read_text(encoding="utf-8")
    return [float(dong) for dong in noi_dung.split()]


def tao_bo_phan_tich() -> argparse.ArgumentParser:
    bo = argparse.ArgumentParser(
        description="Thống kê nhanh một tệp điểm (mỗi dòng một số).")
    bo.add_argument("tep", type=Path, help="đường dẫn tệp điểm")
    bo.add_argument("-n", "--so-le", type=int, default=2,
                    help="số chữ số sau dấu phẩy (mặc định: 2)")
    bo.add_argument("--nguong", type=float, default=5.0,
                    help="điểm đạt tối thiểu (mặc định: 5.0)")
    bo.add_argument("-v", "--chi-tiet", action="store_true",
                    help="in thêm trung vị và độ lệch chuẩn")
    return bo


def main() -> None:
    tham_so = tao_bo_phan_tich().parse_args()
    if not tham_so.tep.exists():
        print(f"Lỗi: không tìm thấy tệp {tham_so.tep}", file=sys.stderr)
        sys.exit(2)
    diem = doc_diem(tham_so.tep)
    n = tham_so.so_le
    so_dat = sum(1 for d in diem if d >= tham_so.nguong)
    print(f"Số điểm     : {len(diem)}")
    print(f"Trung bình  : {statistics.mean(diem):.{n}f}")
    print(f"Thấp – cao  : {min(diem)} – {max(diem)}")
    print(f"Đạt (>= {tham_so.nguong}): {so_dat}/{len(diem)}")
    if tham_so.chi_tiet:
        print(f"Trung vị    : {statistics.median(diem):.{n}f}")
        print(f"Độ lệch chuẩn: {statistics.stdev(diem):.{n}f}")


if __name__ == "__main__":
    main()
