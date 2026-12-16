"""Mô phỏng tung một con xúc xắc 10.000 lần và đếm tần suất từng mặt."""
import random
from collections import Counter

SO_LAN = 10_000

random.seed(2026)                       # cố định để kết quả lặp lại được
ket_qua = [random.randint(1, 6) for _ in range(SO_LAN)]
dem = Counter(ket_qua)

print(f"10 lần tung đầu tiên: {ket_qua[:10]}")
for mat in range(1, 7):
    ti_le = dem[mat] / SO_LAN
    print(f"Mặt {mat}: {dem[mat]:>5} lần ({ti_le:.2%})")
print(f"Giá trị trung bình: {sum(ket_qua) / SO_LAN:.3f}")
