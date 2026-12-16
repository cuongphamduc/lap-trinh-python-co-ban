"""Công cụ biên soạn: tái hiện một phiên REPL từ tệp văn bản.

Mỗi nhóm dòng liền nhau (cách nhau bằng dòng trống) là một lần nhập ở dấu
nhắc >>>. Kết quả in ra đúng như trình thông dịch Python hiển thị.

Chạy: .venv/bin/python code/ch2/p1_cong_cu_repl.py code/ch2/p1_repl_bien.txt
"""

import linecache
import sys
import traceback

noi_dung = open(sys.argv[1], encoding="utf-8").read()
cac_nhom = [n for n in noi_dung.split("\n\n") if n.strip()]
bien = {"__name__": "__main__"}

for so, nhom in enumerate(cac_nhom):
    cac_dong = nhom.strip("\n").split("\n")
    print(">>> " + cac_dong[0])
    for dong in cac_dong[1:]:
        print("... " + dong)
    if len(cac_dong) > 1:
        print("...")
    ten_tep = f"<python-input-{so}>"
    nguon = "\n".join(cac_dong) + "\n"
    linecache.cache[ten_tep] = (len(nguon), None, nguon.splitlines(True),
                                ten_tep)
    try:
        ma = compile(nguon, ten_tep, "single")
    except SyntaxError as loi:
        traceback.print_exception(type(loi), loi, None, file=sys.stdout)
        continue
    try:
        exec(ma, bien)
    except Exception as loi:
        traceback.print_exception(type(loi), loi,
                                  loi.__traceback__.tb_next, file=sys.stdout)
