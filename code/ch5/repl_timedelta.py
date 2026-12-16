from datetime import date, datetime, timedelta
hom_nay = date(2026, 11, 24)
ngay_thi = date(2027, 1, 11)
con_lai = ngay_thi - hom_nay
con_lai
con_lai.days
hom_nay + timedelta(weeks=2)
han_nop = datetime(2026, 11, 30, 23, 59)
bat_dau = datetime(2026, 11, 24, 20, 15)
khoang = han_nop - bat_dau
print(khoang)
khoang.total_seconds() / 3600
hom_nay < ngay_thi
