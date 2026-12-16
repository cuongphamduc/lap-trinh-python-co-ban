"""Biểu đồ tần suất (histogram): phân bố điểm cuối kỳ."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv")
diem = df["cuoi_ky"].dropna()

fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
ax.hist(diem, bins=range(0, 11), edgecolor="white")
ax.axvline(diem.mean(), color="black", linestyle="--",
           label=f"Trung bình = {diem.mean():.2f}")
ax.set_xticks(range(0, 11))
ax.set_xlabel("Điểm cuối kỳ")
ax.set_ylabel("Số sinh viên")
ax.set_title("Phân bố điểm cuối kỳ của 35 sinh viên")
ax.legend()
fig.savefig("bieu_do_hist.png", dpi=150)
