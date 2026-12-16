from pathlib import Path

THU_MUC_GOC = Path(__file__).parent       # thư mục chứa chính tệp .py này
tep_diem = THU_MUC_GOC / "diem.txt"

print(tep_diem.name, tep_diem.exists())
print(tep_diem.is_absolute())
print(Path("diem.txt").is_absolute())
