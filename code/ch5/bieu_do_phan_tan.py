"""Biểu đồ phân tán: quan hệ giữa số giờ tự học và điểm cuối kỳ."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv").dropna()

fig, ax = plt.subplots(figsize=(6, 3.8), layout="constrained")
for lop, nhom in df.groupby("lop"):     # mỗi lớp một màu
    ax.scatter(nhom["gio_tu_hoc"], nhom["cuoi_ky"], s=45, alpha=0.8,
               label=lop)
ax.set_xlabel("Số giờ tự học mỗi tuần")
ax.set_ylabel("Điểm cuối kỳ")
ax.set_title("Tự học nhiều hơn thường đi kèm điểm cao hơn")
ax.grid(True, alpha=0.3)
ax.legend(title="Lớp")
fig.savefig("bieu_do_phan_tan.png", dpi=150)
