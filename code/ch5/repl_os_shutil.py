import os
for thu_muc, cac_thu_muc_con, cac_tep in os.walk("tai_ve"):
    cac_thu_muc_con.sort()
    print(thu_muc, sorted(cac_tep))

duong_dan = os.path.join("tai_ve", "tai_lieu", "de_cuong.docx")
duong_dan
os.path.dirname(duong_dan), os.path.basename(duong_dan)
os.path.splitext(duong_dan)
os.path.isfile(duong_dan), os.path.getsize(duong_dan)
os.name, os.sep
# --- shutil
import shutil
shutil.copytree("tai_ve", "ban_sao/tai_ve")
sorted(os.listdir("ban_sao/tai_ve"))
shutil.make_archive("tai_ve_nen", "zip", base_dir="tai_ve")
shutil.unpack_archive("tai_ve_nen.zip", "khoi_phuc")
sorted(os.listdir("khoi_phuc/tai_ve/ma_nguon"))
shutil.move("khoi_phuc/tai_ve/khac/nhac_nen.mp3", "khoi_phuc/nhac.mp3")
shutil.which("python3") is not None
shutil.which("lenh_khong_co") is None
dia = shutil.disk_usage(".")
dia.free < dia.total
shutil.rmtree("ban_sao")
shutil.rmtree("khoi_phuc")
os.remove("tai_ve_nen.zip")
os.path.exists("khoi_phuc")
# --- subprocess
import subprocess, sys
kq = subprocess.run([sys.executable, "--version"], capture_output=True, text=True)
kq.returncode, kq.stdout
