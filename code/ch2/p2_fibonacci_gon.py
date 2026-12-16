def fib(n: int) -> int:
    """Số Fibonacci thứ n (fib(0) = 0, fib(1) = 1)."""
    if n < 2:                          # hai trường hợp cơ sở
        return n
    return fib(n - 1) + fib(n - 2)


def fib_lap(n: int) -> int:
    truoc, sau = 0, 1
    for _ in range(n):
        truoc, sau = sau, truoc + sau  # gán đồng thời hai biến
    return truoc


for i in range(10):
    print(fib(i), end=" ")
print()
print(fib_lap(30), fib_lap(90))
