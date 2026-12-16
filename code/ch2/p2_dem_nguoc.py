def dem_nguoc(n: int) -> None:
    if n == 0:                 # điều kiện dừng
        print("Hết giờ!")
        return
    print(n)
    dem_nguoc(n - 1)           # bài toán nhỏ hơn: đếm từ n - 1


dem_nguoc(3)
