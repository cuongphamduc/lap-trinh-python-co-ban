import json

with open("sinh_vien.json", encoding="utf-8") as tep:
    sv = json.load(tep)

print(type(sv), sv["ho_ten"], sv["da_tot_nghiep"], sv["ghi_chu"])
print("Điểm trung bình:", sum(sv["diem"]) / len(sv["diem"]))
