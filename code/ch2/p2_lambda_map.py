ds_diem = [7.5, 9.0, 3.5, 6.0, 4.5]

cong_thuong = list(map(lambda d: d + 0.5, ds_diem))
print(cong_thuong)

dat = list(filter(lambda d: d >= 5, ds_diem))
print(dat)
