from kho_luu_tru import KhoCSV, KhoJSON, sao_chep

du_lieu = [
    {"ma_sv": "B24DCCN001", "ho_ten": "Nguyễn Văn An", "diem_tb": 8.17},
    {"ma_sv": "B24DCCN002", "ho_ten": "Trần Thị Bình", "diem_tb": 6.75},
]
kho_json = KhoJSON("sinh_vien.json")
kho_csv = KhoCSV("sinh_vien.csv")

kho_json.luu(du_lieu)
print("Đã chép", sao_chep(kho_json, kho_csv), "bản ghi")
print(kho_csv.tep.read_text(encoding="utf-8"))
print(kho_csv.nap()[0])
