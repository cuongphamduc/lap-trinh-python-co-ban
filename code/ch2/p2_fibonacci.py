def fib(n: int) -> int:
    """Số Fibonacci thứ n (fib(0) = 0, fib(1) = 1)."""
    if n < 2:                          # hai trường hợp cơ sở: n = 0, n = 1
        return n
    return fib(n - 1) + fib(n - 2)


for i in range(10):
    print(fib(i), end=" ")
print()
