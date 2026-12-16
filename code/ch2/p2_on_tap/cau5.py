tong = 0
for i in range(1, 10):
    if i % 2 == 0:
        continue
    if i > 7:
        break
    tong += i
print(i, tong)
