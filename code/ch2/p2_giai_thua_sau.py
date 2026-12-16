def giai_thua(n: int) -> int:
    if n <= 1:
        return 1
    return n * giai_thua(n - 1)


print(giai_thua(5000))
