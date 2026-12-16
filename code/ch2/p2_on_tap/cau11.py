def chia(a, b):
    try:
        ket_qua = a / b
    except ZeroDivisionError:
        print("A", end=" ")
        return None
    else:
        print("B", end=" ")
        return ket_qua
    finally:
        print("C", end=" ")


print(chia(6, 3))
print(chia(6, 0))
