from pathlib import Path


def thong_ke_tep(ten_tep: str) -> tuple[int, int, int]:
    """Trả về (số dòng, số từ, số ký tự) của một tệp văn bản."""
    noi_dung = Path(ten_tep).read_text(encoding="utf-8")
    so_dong = len(noi_dung.splitlines())
    so_tu = len(noi_dung.split())
    return so_dong, so_tu, len(noi_dung)


for ten_tep in ["bai_tho.txt", "khong_co.txt"]:
    try:
        so_dong, so_tu, so_ky_tu = thong_ke_tep(ten_tep)
    except FileNotFoundError:
        print(f"{ten_tep}: không tìm thấy tệp")
    else:
        print(f"{ten_tep}: {so_dong} dòng, {so_tu} từ, {so_ky_tu} ký tự")
