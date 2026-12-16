"""Tạo thư mục mẫu để thử các ví dụ về os, pathlib và shutil."""
import shutil
from pathlib import Path

goc = Path("tai_ve")
if goc.exists():
    shutil.rmtree(goc)                  # xoá cả cây thư mục cũ (cẩn thận!)
goc.mkdir()

cac_tep = ["bai_giang_c5.pdf", "de_cuong.docx", "anh_lop.jpg", "so_do.png",
           "bai_tap_1.py", "bai_tap_2.py", "diem_gk.csv", "ghi_chu.txt",
           "nhac_nen.mp3"]
for ten in cac_tep:
    (goc / ten).write_text(f"Nội dung mẫu của {ten}\n", encoding="utf-8")
print(f"Đã tạo {len(cac_tep)} tệp trong thư mục {goc}/")
