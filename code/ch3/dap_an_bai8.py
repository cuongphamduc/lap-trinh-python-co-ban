def dao_tu_dien(d: dict) -> dict:
    ket_qua = {}
    for khoa, gia_tri in d.items():
        ket_qua.setdefault(gia_tri, []).append(khoa)
    return ket_qua


print(dao_tu_dien({"An": "CN01", "Bình": "CN02", "Cường": "CN01"}))
