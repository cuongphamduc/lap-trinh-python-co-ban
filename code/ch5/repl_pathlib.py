from pathlib import Path
p = Path("tai_ve") / "bai_giang_c5.pdf"
p
p.name, p.stem, p.suffix
p.parent
p.exists(), p.is_file(), p.is_dir()
p.stat().st_size
p.with_suffix(".txt")
# --- duyet
goc = Path("tai_ve")
sorted(q.name for q in goc.iterdir())[:4]
[q.name for q in sorted(goc.glob("*.py"))]
sorted(str(q) for q in Path(".").rglob("*.txt"))
moi = goc / "bai_nop" / "tuan_1"
moi.mkdir(parents=True, exist_ok=True)
ghi_chu = moi / "ghi_chu.txt"
ghi_chu.write_text("Nộp trước thứ Sáu\n", encoding="utf-8")
ghi_chu.read_text(encoding="utf-8")
import shutil
shutil.copy(goc / "bai_tap_1.py", moi / "bai_tap_1.py")
(goc / "so_do.png").copy(moi / "so_do_ban_sao.png")
sorted(q.name for q in moi.iterdir())
shutil.rmtree(goc / "bai_nop")
(goc / "khong_co.txt").read_text(encoding="utf-8")
