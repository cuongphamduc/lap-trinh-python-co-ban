tong_giay = 3725

gio = tong_giay // 3600
so_giay_con_lai = tong_giay % 3600
phut = so_giay_con_lai // 60
giay = so_giay_con_lai % 60

print(f"{tong_giay} giây = {gio} giờ {phut} phút {giay} giây")
