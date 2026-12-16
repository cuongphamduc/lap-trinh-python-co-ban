"""Hồi quy tuyến tính: dự đoán điểm thi từ số giờ tự học mỗi tuần."""
import matplotlib.pyplot as plt
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, r2_score
from sklearn.model_selection import train_test_split

# 1. Dữ liệu tổng hợp: 120 sinh viên (có seed để lặp lại được)
rng = np.random.default_rng(42)
gio = rng.uniform(1, 20, size=120)
diem = np.clip(3.0 + 0.32 * gio + rng.normal(0, 0.9, size=120), 0, 10)

X = gio.reshape(-1, 1)                  # ma trận đặc trưng: 120 hàng, 1 cột
y = diem                                # nhãn cần dự đoán

# 2. Chia dữ liệu: 75% để huấn luyện, 25% để kiểm tra
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42)
print("Kích thước tập huấn luyện:", X_train.shape)
print("Kích thước tập kiểm tra  :", X_test.shape)

# 3. Huấn luyện
mo_hinh = LinearRegression()
mo_hinh.fit(X_train, y_train)
a = mo_hinh.coef_[0]
b = mo_hinh.intercept_
print(f"Mô hình học được: điểm = {a:.3f} * giờ + {b:.3f}")

# 4. Dự đoán và đánh giá trên tập kiểm tra
y_du_doan = mo_hinh.predict(X_test)
print(f"Sai số tuyệt đối trung bình (MAE): "
      f"{mean_absolute_error(y_test, y_du_doan):.3f}")
print(f"Hệ số xác định R2: {r2_score(y_test, y_du_doan):.3f}")

# 5. Dùng mô hình cho dữ liệu mới
gio_moi = np.array([[5], [10], [15]])
for g, d in zip(gio_moi[:, 0], mo_hinh.predict(gio_moi)):
    print(f"Tự học {g:>2} giờ/tuần -> dự đoán {d:.1f} điểm")

# 6. Vẽ dữ liệu và đường hồi quy
fig, ax = plt.subplots(figsize=(6.4, 4), layout="constrained")
ax.scatter(X_train, y_train, s=28, alpha=0.7, label="Tập huấn luyện")
ax.scatter(X_test, y_test, s=40, marker="^", label="Tập kiểm tra")
x_ve = np.array([[0], [21]])
ax.plot(x_ve, mo_hinh.predict(x_ve), color="black", linewidth=2,
        label=f"Đường hồi quy: y = {a:.2f}x + {b:.2f}")
ax.set_xlabel("Số giờ tự học mỗi tuần")
ax.set_ylabel("Điểm thi")
ax.set_ylim(0, 10.5)
ax.grid(True, alpha=0.3)
ax.legend()
fig.savefig("hoi_quy.png", dpi=150)
