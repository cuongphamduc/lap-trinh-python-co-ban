from collections import Counter
from pathlib import Path

import matplotlib.pyplot as plt

from tan_suat_tu import tach_tu
from tu_dung import TU_DUNG

cac_tu = tach_tu(Path("van_ban.txt").read_text(encoding="utf-8"))
dem = Counter(tu for tu in cac_tu if tu not in TU_DUNG)
tu, so_lan = zip(*dem.most_common(12))

plt.figure(figsize=(8, 4))
plt.bar(tu, so_lan)
plt.ylabel("Số lần xuất hiện")
plt.title("12 từ xuất hiện nhiều nhất (đã bỏ từ dừng)")
plt.tight_layout()
plt.savefig("tan_suat.png", dpi=150)
