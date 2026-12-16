from pathlib import Path

thu_muc = Path(".")                       # thư mục làm việc hiện tại
for tep in sorted(thu_muc.glob("*.txt")):
    so_dong = len(tep.read_text(encoding="utf-8").splitlines())
    print(f"{tep.name:<15} {so_dong} dòng")

print(sorted(thu_muc.rglob("diem.txt")))
