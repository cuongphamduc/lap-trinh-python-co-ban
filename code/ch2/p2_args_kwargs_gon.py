def tinh_tong(*cac_so):
    print("cac_so =", cac_so)
    return sum(cac_so)


def in_ho_so(ma_sv, **thong_tin):
    print(f"Sinh viên {ma_sv}: {thong_tin}")


print(tinh_tong(10, 20, 30))
in_ho_so("B25DCCN001", ho_ten="Nguyễn Văn An", diem=8.5)
