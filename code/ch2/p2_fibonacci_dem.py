import time

so_loi_goi = 0


def fib(n: int) -> int:
    global so_loi_goi
    so_loi_goi += 1
    if n < 2:
        return n
    return fib(n - 1) + fib(n - 2)


def fib_lap(n: int) -> int:
    truoc, sau = 0, 1
    for _ in range(n):
        truoc, sau = sau, truoc + sau
    return truoc


for n in [10, 20, 30, 35]:
    so_loi_goi = 0
    bat_dau = time.perf_counter()
    ket_qua = fib(n)
    thoi_gian = time.perf_counter() - bat_dau
    print(f"fib({n}) = {ket_qua:>8}  số lời gọi: {so_loi_goi:>8}"
          f"  thời gian: {thoi_gian:.4f} giây")

print(fib_lap(30), fib_lap(90))
