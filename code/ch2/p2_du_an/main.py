import diem_so

ds_diem = []
for cc, gk, ck in [(9, 8, 8), (10, 6, 7), (8, 9, 9.5)]:
    diem = diem_so.tinh_diem_hp(cc, gk, ck)
    ds_diem.append(diem)
    print(f"{diem} - {diem_so.xep_loai(diem)}")

print(f"Trung bình lớp: {diem_so.trung_binh(ds_diem):.2f}")
print(f"Ngưỡng đạt: {diem_so.DIEM_DAT}")
