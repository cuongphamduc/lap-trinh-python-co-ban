def chuan_hoa_ho_ten(ho_ten: str) -> str:
    """Bỏ khoảng trắng thừa và viết hoa chữ cái đầu mỗi từ."""
    cac_tu = ho_ten.split()
    return " ".join(tu.capitalize() for tu in cac_tu)


def tach_ho_ten(ho_ten: str) -> tuple[str, str]:
    """Tách họ tên đã chuẩn hoá thành (họ và đệm, tên)."""
    *ho_dem, ten = ho_ten.split()
    return " ".join(ho_dem), ten


ds = ["  nguyễn   văn AN", "TRẦN thị bình  ", "lê minh cường"]
for tho in ds:
    sach = chuan_hoa_ho_ten(tho)
    ho_dem, ten = tach_ho_ten(sach)
    print(f"{tho!r:<22} -> {sach:<15} | tên: {ten}")
