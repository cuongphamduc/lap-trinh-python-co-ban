def diem_trung_binh(ds_diem):
    tong = 0
    for i in range(1, len(ds_diem)):
        tong = tong + ds_diem[i]
    return tong / len(ds_diem)


print(diem_trung_binh([10, 8, 6]))     # mong đợi 8.0
