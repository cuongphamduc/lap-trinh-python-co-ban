class BoDem:
    tong = 0

    def __init__(self) -> None:
        BoDem.tong += 1
        self.so_thu_tu = BoDem.tong


a = BoDem()
b = BoDem()
a.tong = 10
print(a.tong, b.tong, BoDem.tong, a.so_thu_tu, b.so_thu_tu)
