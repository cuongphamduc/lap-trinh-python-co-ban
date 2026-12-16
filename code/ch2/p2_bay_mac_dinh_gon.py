def them_diem(diem, ds_diem=[]):         # CẨN THẬN: mặc định là danh sách
    ds_diem.append(diem)
    return ds_diem


print(them_diem(8.0))
print(them_diem(6.5))                    # mong đợi [6.5], nhưng...
