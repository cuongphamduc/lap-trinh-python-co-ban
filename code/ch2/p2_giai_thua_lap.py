import sys


def giai_thua_lap(n: int) -> int:
    ket_qua = 1
    for i in range(2, n + 1):
        ket_qua *= i
    return ket_qua


print(giai_thua_lap(4), giai_thua_lap(10))
print(sys.getrecursionlimit())
print(len(str(giai_thua_lap(1000))), "chữ số")
