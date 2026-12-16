def diem_trung_binh(ds_diem):
    tong = 0
    for diem in ds_diem:
        tong = tong + diem
    return tong / len(ds_diem)


def bao_cao_lop(ten_lop, ds_diem):
    diem_tb = diem_trung_binh(ds_diem)
    print(f"Lớp {ten_lop}: điểm trung bình {diem_tb:.2f}")


bao_cao_lop("D25CQCN01", [8.0, "7.5", 9.0])
