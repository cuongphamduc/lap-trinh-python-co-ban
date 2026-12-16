"""Phân loại hoa Iris bằng thuật toán k láng giềng gần nhất (KNN)."""
import matplotlib.pyplot as plt
import numpy as np
from sklearn.datasets import load_iris
from sklearn.metrics import (ConfusionMatrixDisplay, accuracy_score,
                             confusion_matrix)
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn.tree import DecisionTreeClassifier

# 1. Nạp dữ liệu có sẵn trong scikit-learn
iris = load_iris()
X, y = iris.data, iris.target
print("Kích thước X:", X.shape, "- kích thước y:", y.shape)
print("Bốn đặc trưng:", ", ".join(iris.feature_names))
print("Ba loài:", iris.target_names.tolist())
print("Mẫu đầu tiên:", X[0], "-> nhãn", y[0])

# 2. Chia dữ liệu, giữ nguyên tỉ lệ ba loài ở cả hai tập
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3, random_state=42, stratify=y)

# 3. Huấn luyện mô hình KNN với k = 5
mo_hinh = KNeighborsClassifier(n_neighbors=5)
mo_hinh.fit(X_train, y_train)

# 4. Dự đoán và đánh giá
y_du_doan = mo_hinh.predict(X_test)
print(f"Độ chính xác trên tập kiểm tra: "
      f"{accuracy_score(y_test, y_du_doan):.4f}")
ma_tran = confusion_matrix(y_test, y_du_doan)
print("Ma trận nhầm lẫn:")
print(ma_tran)

# 5. Dự đoán cho một bông hoa mới đo được
hoa_moi = np.array([[6.0, 2.9, 4.6, 1.4]])
loai = mo_hinh.predict(hoa_moi)[0]
print("Hoa mới thuộc loài:", iris.target_names[loai])
print("Xác suất từng loài:", mo_hinh.predict_proba(hoa_moi)[0])

# 6. Đổi sang mô hình khác: chỉ cần thay đúng một dòng
cay = DecisionTreeClassifier(max_depth=3, random_state=0)
cay.fit(X_train, y_train)
print(f"Độ chính xác của cây quyết định: {cay.score(X_test, y_test):.4f}")

# 7. Vẽ ma trận nhầm lẫn
fig, ax = plt.subplots(figsize=(4.6, 4), layout="constrained")
ConfusionMatrixDisplay(ma_tran, display_labels=iris.target_names).plot(
    ax=ax, cmap="Blues", colorbar=False)
ax.grid(False)                          # ma trận không cần lưới
ax.set_xlabel("Loài mô hình dự đoán")
ax.set_ylabel("Loài thật")
fig.savefig("ma_tran_nham_lan.png", dpi=150)
