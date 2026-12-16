from pathlib import Path

tep = Path("du_lieu") / "lop_d25" / "diem.txt"
print(tep)
print(tep.name, tep.stem, tep.suffix)
print(tep.parent)
print(tep.exists())

tep.parent.mkdir(parents=True, exist_ok=True)     # tạo thư mục nếu chưa có
tep.write_text("8.5\n7.0\n", encoding="utf-8")     # ghi cả tệp một lần
print(tep.exists(), tep.is_file(), tep.parent.is_dir())
print(tep.read_text(encoding="utf-8"))            # đọc cả tệp một lần
print(tep.stat().st_size, "byte")
