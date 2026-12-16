import json

with open("sinh_vien.json", encoding="utf-8") as tep:
    sv = json.load(tep)

print(type(sv))
print(sv["ho_ten"], "-", sv["ma_sv"])
print("Điểm trung bình:", sum(sv["diem"]) / len(sv["diem"]))
print(sv["da_tot_nghiep"], sv["ghi_chu"])
