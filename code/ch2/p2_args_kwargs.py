def tinh_tong(*cac_so):
    print("cac_so =", cac_so)
    tong = 0
    for so in cac_so:
        tong += so
    return tong


print(tinh_tong(1, 2, 3))
print(tinh_tong(10, 20, 30, 40, 50))


def in_ho_so(ma_sv, **thong_tin):
    print(f"Sinh viên {ma_sv}")
    for ten, gia_tri in thong_tin.items():
        print(f"  {ten}: {gia_tri}")


in_ho_so("B25DCCN001", ho_ten="Nguyễn Văn An", lop="D25CQCN01", diem=8.5)
