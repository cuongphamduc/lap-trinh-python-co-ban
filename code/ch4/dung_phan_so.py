from phan_so import PhanSo

a = PhanSo(1, 2)
b = PhanSo(1, 3)

print(a + b)                       # a.__add__(b)
print(a * b)
print(a + b + PhanSo(1, 6))        # (a + b) + 1/6 = 1
print(PhanSo(2, 4) == a)           # 2/4 được rút gọn thành 1/2
print(sorted([a, b, PhanSo(3, 4)]))
print(sum([a, b, b], PhanSo(0)))   # sum cũng dùng phép +
