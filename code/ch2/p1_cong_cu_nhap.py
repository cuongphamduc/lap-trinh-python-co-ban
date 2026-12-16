"""Công cụ biên soạn: chạy một chương trình có input() với dữ liệu từ stdin,
đồng thời in lại dữ liệu đã nhập để phiên chạy trông giống trên terminal.

Chạy: printf '8.5\n' | .venv/bin/python code/ch2/p1_cong_cu_nhap.py \
          code/ch2/p1_xep_loai.py [hạt_giống_ngẫu_nhiên]
"""

import builtins
import random
import runpy
import sys
import traceback

_input_goc = builtins.input


def _input_co_hien(loi_nhac=""):
    gia_tri = _input_goc(loi_nhac)
    print(gia_tri)
    return gia_tri


builtins.input = _input_co_hien
if len(sys.argv) > 2:
    random.seed(int(sys.argv[2]))
tep = sys.argv[1]
sys.argv = [tep]
try:
    runpy.run_path(tep, run_name="__main__")
except SystemExit:
    raise
except BaseException as loi:
    tb = loi.__traceback__
    while tb and tb.tb_frame.f_code.co_filename != tep:
        tb = tb.tb_next
    traceback.print_exception(type(loi), loi, tb, file=sys.stdout)
