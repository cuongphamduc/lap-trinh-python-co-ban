from datetime import date, datetime, timedelta

khai_giang = date(2026, 9, 7)
thi_cuoi_ky = date(2026, 12, 21)

print(khai_giang)
print(khai_giang.year, khai_giang.month, khai_giang.day)
print(khai_giang.strftime("%d/%m/%Y"))

khoang = thi_cuoi_ky - khai_giang
print(khoang.days, "ngày")
print(khai_giang + timedelta(weeks=8))

print(date.today())
print(datetime.now().strftime("%H:%M:%S ngày %d/%m/%Y"))
