he_so = 2                      # biến toàn cục
diem = 5.0                     # biến toàn cục


def nhan_he_so(x):
    ket_qua = x * he_so        # x, ket_qua: cục bộ; he_so: đọc toàn cục
    return ket_qua


def cong_diem_thuong():
    diem = 10.0                # tạo biến cục bộ MỚI, cũng tên diem
    print("Trong hàm:", diem)


print(nhan_he_so(5))
cong_diem_thuong()
print("Ngoài hàm:", diem)
print(ket_qua)
