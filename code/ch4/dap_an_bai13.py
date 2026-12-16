from functools import wraps


def dem_loi_goi(ham):
    @wraps(ham)
    def boc(*args, **kwargs):
        boc.so_lan += 1
        return ham(*args, **kwargs)

    boc.so_lan = 0
    return boc


@dem_loi_goi
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(20), fib.so_lan)
