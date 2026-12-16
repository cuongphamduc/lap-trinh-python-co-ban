ds_diem = [8.0, 6.5, 9.0]
try:
    diem_tb = sum(ds_diem) / len(ds_dem)     # gõ nhầm tên biến
except:
    diem_tb = 0                              # "nuốt" mọi lỗi
print("Điểm trung bình:", diem_tb)
