def binh_phuong_in(x):
    print(x * x)        # chỉ in ra màn hình, không trả về gì


def binh_phuong(x):
    return x * x        # trả giá trị về cho nơi gọi


a = binh_phuong_in(4)
b = binh_phuong(4)
print("a =", a)
print("b =", b)
print(binh_phuong(3) + binh_phuong(4))
