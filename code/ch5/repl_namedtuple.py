from collections import namedtuple
Diem = namedtuple("Diem", ["mon", "he_so", "diem"])
d = Diem("Python", 3, 8.5)
d
d.mon, d.diem
d[0], d[2]
mon, he_so, diem = d
d._replace(diem=9.0)
d._asdict()
d.diem = 10
