from pathlib import Path

ten_tep = "p2_tep/khong_co.txt"

# Cách 1 - LBYL: kiểm tra trước khi làm
if Path(ten_tep).exists():
    noi_dung = Path(ten_tep).read_text(encoding="utf-8")
else:
    noi_dung = ""
print(repr(noi_dung))

# Cách 2 - EAFP: cứ làm, nếu lỗi thì xử lý
try:
    noi_dung = Path(ten_tep).read_text(encoding="utf-8")
except FileNotFoundError:
    noi_dung = ""
print(repr(noi_dung))
