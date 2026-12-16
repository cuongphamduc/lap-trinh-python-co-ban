import re

MAU_MA_SV = r"[BN]\d{2}[A-Z]{4}\d{3}"


def chuan_hoa_ma(ma: str) -> str:
    ma = ma.strip().upper()
    if re.fullmatch(MAU_MA_SV, ma) is None:
        raise ValueError(f"Mã sinh viên không hợp lệ: {ma!r}")
    return ma


for thu in [" b24dccn007 ", "B24DC007"]:
    try:
        print(chuan_hoa_ma(thu))
    except ValueError as loi:
        print("Lỗi:", loi)
