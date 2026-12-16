from collections import defaultdict
ds = [("CN01", "An"), ("CN02", "Bình"), ("CN01", "Chi"),
      ("CN02", "Dũng"), ("CN01", "Giang")]
theo_lop = {}
for lop, ten in ds:
    theo_lop[lop].append(ten)

theo_lop = defaultdict(list)
for lop, ten in ds:
    theo_lop[lop].append(ten)

theo_lop
dict(theo_lop)
si_so = defaultdict(int)
for lop, _ in ds:
    si_so[lop] += 1

dict(si_so)
