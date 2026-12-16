def chuyen_dia(n: int, nguon: str, dich: str, trung_gian: str) -> int:
    """In các bước chuyển n đĩa từ nguồn sang đích; trả về số bước."""
    if n == 0:                                    # điều kiện dừng
        return 0
    so_buoc = chuyen_dia(n - 1, nguon, trung_gian, dich)
    print(f"Chuyển đĩa {n}: {nguon} -> {dich}")
    so_buoc += 1
    so_buoc += chuyen_dia(n - 1, trung_gian, dich, nguon)
    return so_buoc


print("Tổng số bước:", chuyen_dia(3, "A", "C", "B"))
