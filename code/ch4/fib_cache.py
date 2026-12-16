import time
from functools import lru_cache

so_loi_goi = 0


def fib_cham(n: int) -> int:
    global so_loi_goi
    so_loi_goi += 1
    return n if n < 2 else fib_cham(n - 1) + fib_cham(n - 2)


@lru_cache(maxsize=None)
def fib_nhanh(n: int) -> int:
    return n if n < 2 else fib_nhanh(n - 1) + fib_nhanh(n - 2)


for ham in (fib_cham, fib_nhanh):
    bat_dau = time.perf_counter()
    ket_qua = ham(30)
    ms = (time.perf_counter() - bat_dau) * 1000
    print(f"{ham.__name__}(30) = {ket_qua}, hết {ms:.3f} ms")

print("Số lời gọi của fib_cham:", so_loi_goi)
print(fib_nhanh.cache_info())
print(fib_nhanh(200))
