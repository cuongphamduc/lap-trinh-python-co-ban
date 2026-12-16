import json

sv = {"ho_ten": "Trần Thị Bình", "diem": 9.0}

print(json.dumps(sv))                          # mặc định
print(json.dumps(sv, ensure_ascii=False))      # giữ nguyên tiếng Việt

chuoi = '{"lop": "D25CQCN01", "si_so": 62}'
lop = json.loads(chuoi)                        # chuỗi JSON -> từ điển
print(lop["si_so"] + 1)
