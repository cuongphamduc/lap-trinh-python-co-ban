def diem_trung_binh(ds_diem):
    tong = 0
    for i in range(len(ds_diem)):          # đã sửa: bắt đầu từ chỉ số 0
        tong = tong + ds_diem[i]
    return tong / len(ds_diem)


assert diem_trung_binh([10, 8, 6]) == 8.0
assert diem_trung_binh([5]) == 5.0
print("Mọi kiểm tra đều đạt.")
