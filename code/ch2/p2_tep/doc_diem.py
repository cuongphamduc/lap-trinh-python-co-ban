ds_diem = []
with open("diem.txt", encoding="utf-8") as tep:
    for dong in tep:
        ds_diem.append(float(dong))       # float() tự bỏ qua "\n" ở cuối

print(ds_diem)
diem_tb = sum(ds_diem) / len(ds_diem)
print(f"Số bài: {len(ds_diem)}, trung bình: {diem_tb:.2f}")
