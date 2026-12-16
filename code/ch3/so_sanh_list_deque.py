import time
from collections import deque


def do_list(n: int) -> float:
    hang = list(range(n))
    bat_dau = time.perf_counter()
    while hang:
        hang.pop(0)
    return time.perf_counter() - bat_dau


def do_deque(n: int) -> float:
    hang = deque(range(n))
    bat_dau = time.perf_counter()
    while hang:
        hang.popleft()
    return time.perf_counter() - bat_dau


print(f"{'n':>8} {'list.pop(0)':>14} {'deque.popleft()':>17}")
for n in [25_000, 50_000, 100_000, 200_000]:
    print(f"{n:>8} {do_list(n):>12.4f} s {do_deque(n):>15.4f} s")
