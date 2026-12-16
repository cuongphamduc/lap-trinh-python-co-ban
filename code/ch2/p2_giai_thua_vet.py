def giai_thua(n: int, muc: int = 0) -> int:
    le = "    " * muc                  # thụt lề theo độ sâu của lời gọi
    print(f"{le}gọi giai_thua({n})")
    if n <= 1:
        print(f"{le}trả về 1")
        return 1
    ket_qua = n * giai_thua(n - 1, muc + 1)
    print(f"{le}trả về {ket_qua}")
    return ket_qua


giai_thua(4)
