from pathlib import Path

tep = Path("du_lieu") / "lop_d25" / "diem.txt"
print(tep, tep.name, tep.suffix, tep.parent)
print(tep.exists())

tep.parent.mkdir(parents=True, exist_ok=True)     # tạo thư mục nếu chưa có
tep.write_text("8.5\n7.0\n", encoding="utf-8")     # ghi cả tệp một lần
print(tep.exists(), tep.read_text(encoding="utf-8").splitlines())
