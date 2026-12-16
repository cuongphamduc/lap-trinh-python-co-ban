def bi_an(n):
    if n == 0:
        return 0
    return n % 10 + bi_an(n // 10)


print(bi_an(2026))
