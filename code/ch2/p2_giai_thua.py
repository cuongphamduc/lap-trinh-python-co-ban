def giai_thua(n: int) -> int:
    """Tính n! = 1 * 2 * ... * n bằng đệ quy (n >= 0)."""
    if n <= 1:                         # điều kiện dừng
        return 1
    return n * giai_thua(n - 1)        # bước đệ quy


print(giai_thua(4))
print(giai_thua(10))
