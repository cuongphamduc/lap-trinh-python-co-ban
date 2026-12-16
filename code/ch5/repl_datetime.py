from datetime import date, datetime, time
khai_giang = date(2026, 9, 7)
khai_giang
khai_giang.year, khai_giang.month, khai_giang.day
khai_giang.weekday(), khai_giang.isoweekday()
gio_thi = datetime(2027, 1, 11, 7, 30)
print(gio_thi)
gio_thi.date(), gio_thi.time()
datetime.combine(khai_giang, time(13, 0))
date(2026, 2, 30)
# --- homnay
date.today()
datetime.now()
