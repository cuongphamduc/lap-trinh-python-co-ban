def la_so_nguyen_to(n: int) -> bool:
    """Trả về True nếu n là số nguyên tố."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:              # chỉ cần thử các ước đến căn bậc hai
        if n % i == 0:
            return False
        i += 1
    return True


ds = []
for so in range(1, 51):
    if la_so_nguyen_to(so):
        ds.append(so)
print(ds)
print("Có", len(ds), "số nguyên tố trong khoảng 1..50")
