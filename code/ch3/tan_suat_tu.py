"""Thống kê tần suất từ trong một tệp văn bản tiếng Việt."""
import re
import unicodedata
from pathlib import Path


def tach_tu(van_ban: str) -> list[str]:
    """Làm sạch văn bản rồi tách thành danh sách các từ (chữ thường)."""
    van_ban = unicodedata.normalize("NFC", van_ban).lower()
    van_ban = re.sub(r"[^\w\s]", " ", van_ban)   # dấu câu -> dấu cách
    return van_ban.split()


def dem_tan_suat(cac_tu: list[str]) -> dict[str, int]:
    """Đếm số lần xuất hiện của mỗi từ."""
    dem = {}
    for tu in cac_tu:
        dem[tu] = dem.get(tu, 0) + 1
    return dem


def top_n(dem: dict[str, int], n: int) -> list[tuple[str, int]]:
    """Trả về n cặp (từ, số lần) xuất hiện nhiều nhất."""
    xep_hang = sorted(dem.items(), key=lambda cap: (-cap[1], cap[0]))
    return xep_hang[:n]


if __name__ == "__main__":
    van_ban = Path("van_ban.txt").read_text(encoding="utf-8")
    cac_tu = tach_tu(van_ban)
    dem = dem_tan_suat(cac_tu)
    print(f"Tổng số từ: {len(cac_tu)}, số từ khác nhau: {len(dem)}")
    for tu, so_lan in top_n(dem, 10):
        print(f"{tu:<8}{so_lan:>3}  {'#' * so_lan}")
