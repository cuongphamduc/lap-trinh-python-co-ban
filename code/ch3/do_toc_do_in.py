import timeit

n = 1_000_000
ds = list(range(n))
tap = set(ds)

t_ds = timeit.timeit(lambda: n - 1 in ds, number=100)
t_tap = timeit.timeit(lambda: n - 1 in tap, number=100)
print(f"list: {t_ds:.4f} giây")
print(f"set : {t_tap:.6f} giây")
print(f"set nhanh hơn khoảng {t_ds / t_tap:,.0f} lần")
