"""So sánh tốc độ tính toán giữa list thuần Python và mảng NumPy."""
import timeit

import numpy as np

N = 1_000_000
ds = list(range(N))
mang = np.arange(N)


def binh_phuong_list():
    return [x * x for x in ds]


def binh_phuong_numpy():
    return mang * mang


t_list = min(timeit.repeat(binh_phuong_list, number=10, repeat=5)) / 10
t_numpy = min(timeit.repeat(binh_phuong_numpy, number=10, repeat=5)) / 10
t_sum_list = min(timeit.repeat(lambda: sum(ds), number=10, repeat=5)) / 10
t_sum_numpy = min(timeit.repeat(mang.sum, number=10, repeat=5)) / 10

print(f"Bình phương 1 triệu số - list : {t_list * 1000:7.2f} ms")
print(f"Bình phương 1 triệu số - NumPy: {t_numpy * 1000:7.2f} ms")
print(f"  -> NumPy nhanh hơn khoảng {t_list / t_numpy:.0f} lần")
print(f"Tính tổng 1 triệu số   - list : {t_sum_list * 1000:7.2f} ms")
print(f"Tính tổng 1 triệu số   - NumPy: {t_sum_numpy * 1000:7.2f} ms")
print(f"  -> NumPy nhanh hơn khoảng {t_sum_list / t_sum_numpy:.0f} lần")
