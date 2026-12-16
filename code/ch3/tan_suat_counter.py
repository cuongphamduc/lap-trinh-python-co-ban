from collections import Counter
from pathlib import Path

from tan_suat_tu import tach_tu
from tu_dung import TU_DUNG

cac_tu = tach_tu(Path("van_ban.txt").read_text(encoding="utf-8"))

dem = Counter(cac_tu)
print(dem.most_common(5))
print("python:", dem["python"], "| java:", dem["java"])

noi_dung = [tu for tu in cac_tu if tu not in TU_DUNG]
print(Counter(noi_dung).most_common(5))

# Đếm cặp tiếng liền nhau, bỏ cặp có chứa từ dừng
cap = [
    f"{a} {b}" for a, b in zip(cac_tu, cac_tu[1:])
    if a not in TU_DUNG and b not in TU_DUNG
]
for cum, so_lan in Counter(cap).most_common(6):
    print(f"{cum:<14}{so_lan}")
