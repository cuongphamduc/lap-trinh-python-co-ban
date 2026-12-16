import unicodedata


def la_doi_xung(cau: str) -> bool:
    cau = cau.lower().replace("đ", "d")
    tach = unicodedata.normalize("NFD", cau)
    ky_tu = [c for c in tach if c.isalnum()]
    return ky_tu == ky_tu[::-1]


for cau in ["A man, a plan, a canal: Panama", "Tôi đi học", "Ma đã đâm"]:
    print(f"{cau!r}: {la_doi_xung(cau)}")
