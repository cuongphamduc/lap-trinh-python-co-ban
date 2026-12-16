import json
from sinh_vien import SinhVien
an = SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 7.5])
try:
    json.dumps(an)
except TypeError as loi:
    print("TypeError:", loi)

json.dumps(an.thanh_dict(), ensure_ascii=False)
