"""Hai biểu đồ trong một hình: tỉ lệ và số lượng xếp loại học lực."""
import matplotlib.pyplot as plt
import pandas as pd

df = pd.read_csv("ket_qua_tong_ket.csv")    # tệp đã ghi ở mục 5.2.2
thu_tu = ["Xuất sắc", "Giỏi", "Khá", "Trung bình", "Yếu", "Kém"]
dem = df["xep_loai"].value_counts().reindex(thu_tu)

fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(8, 3.4),
                               layout="constrained")
ax1.pie(dem, labels=dem.index, autopct="%1.0f%%", startangle=90,
        counterclock=False)
ax1.set_title("Tỉ lệ xếp loại")

ax2.barh(dem.index, dem.values)
ax2.invert_yaxis()                      # để "Xuất sắc" nằm trên cùng
ax2.bar_label(ax2.containers[0], padding=3)
ax2.set_xlabel("Số sinh viên")
ax2.set_title("Số lượng theo xếp loại")

fig.suptitle("Xếp loại học lực của 35 sinh viên có điểm tổng kết")
fig.savefig("bieu_do_tron.png", dpi=150)
