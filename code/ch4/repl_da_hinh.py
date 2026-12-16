from phan_so import PhanSo
from lop_hoc import LopHoc
len("PTIT"), len([1, 2, 3]), len({"a": 1}), len(LopHoc("D24"))
3 + 4
"3" + "4"
[3] + [4]
print(PhanSo(1, 2) + PhanSo(1, 3))
for x in (3, "ba", [3], PhanSo(3)):
    print(type(x).__name__, x, sep=": ", end=" | ")

