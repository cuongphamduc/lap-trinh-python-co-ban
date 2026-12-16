import math
import random as rd
from datetime import date, timedelta

print(math.pi, math.sqrt(16))
print(math.floor(7.8), math.ceil(7.2), math.gcd(12, 18))

rd.seed(7)                               # cố định dãy số ngẫu nhiên
ds_sv = ["An", "Bình", "Cường", "Dung", "Giang"]
print(rd.randint(1, 6), rd.choice(ds_sv), rd.sample(ds_sv, 2))

khai_giang = date(2026, 9, 7)
thi_cuoi_ky = date(2026, 12, 21)
print(khai_giang.strftime("%d/%m/%Y"), khai_giang.year)
print((thi_cuoi_ky - khai_giang).days, "ngày")
print(khai_giang + timedelta(weeks=8))
