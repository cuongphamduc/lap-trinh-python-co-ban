n = int(input("Nhập một số nguyên lớn hơn 1: "))

for uoc in range(2, n):
    if n % uoc == 0:
        print(f"{n} không phải số nguyên tố vì chia hết cho {uoc}.")
        break
else:
    print(f"{n} là số nguyên tố.")
