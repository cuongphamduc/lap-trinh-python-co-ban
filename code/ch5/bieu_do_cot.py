"""Biểu đồ cột: so sánh điểm trung bình giữa kỳ và cuối kỳ của ba lớp."""
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv")
tb = df.groupby("lop")[["giua_ky", "cuoi_ky"]].mean()

x = np.arange(len(tb))                  # vị trí các nhóm cột: 0, 1, 2
rong = 0.38
fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
cot_gk = ax.bar(x - rong / 2, tb["giua_ky"], rong, label="Giữa kỳ")
cot_ck = ax.bar(x + rong / 2, tb["cuoi_ky"], rong, label="Cuối kỳ")
ax.bar_label(cot_gk, fmt="%.2f")        # ghi giá trị trên đầu cột
ax.bar_label(cot_ck, fmt="%.2f")
ax.set_xticks(x, tb.index)
ax.set_ylabel("Điểm trung bình")
ax.set_ylim(0, 10)
ax.set_title("Điểm trung bình theo lớp")
ax.legend()
fig.savefig("bieu_do_cot.png", dpi=150)
