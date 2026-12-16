"""Biểu đồ đường: điểm cuối kỳ trung bình theo số buổi vắng."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv")
tb = df.groupby("vang")["cuoi_ky"].mean()

fig, ax = plt.subplots(figsize=(6, 3.6), layout="constrained")
ax.plot(tb.index, tb.values, marker="o", linewidth=2,
        label="Điểm cuối kỳ trung bình")
ax.set_title("Vắng học càng nhiều, điểm càng thấp")
ax.set_xlabel("Số buổi vắng trong học kỳ")
ax.set_ylabel("Điểm (thang 10)")
ax.set_ylim(0, 10)
ax.grid(True, alpha=0.3)
ax.legend()
fig.savefig("bieu_do_duong.png", dpi=150)
