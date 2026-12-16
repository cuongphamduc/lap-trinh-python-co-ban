def ngoac_hop_le(bieu_thuc: str) -> bool:
    """Kiểm tra các dấu ngoặc trong biểu thức có đóng mở đúng không."""
    mo, dong = "([{", ")]}"
    ngan_xep = []
    for ky_tu in bieu_thuc:
        if ky_tu in mo:
            ngan_xep.append(ky_tu)
        elif ky_tu in dong:
            if not ngan_xep:
                return False          # ngoặc đóng mà chưa có ngoặc mở
            ngoac_mo = ngan_xep.pop()
            if mo.index(ngoac_mo) != dong.index(ky_tu):
                return False          # sai loại ngoặc
    return not ngan_xep               # còn ngoặc mở chưa đóng -> sai


for bt in ["(a + b) * [c - d]", "diem[(i + 1]", "print((x)", "a + b)"]:
    print(f"{bt:<20} -> {ngoac_hop_le(bt)}")
