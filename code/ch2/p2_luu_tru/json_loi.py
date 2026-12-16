import json

chuoi = "{'lop': 'D25CQCN01'}"        # sai: JSON bắt buộc dùng nháy kép
try:
    json.loads(chuoi)
except json.JSONDecodeError as loi:
    print("Tệp JSON hỏng:", loi)
