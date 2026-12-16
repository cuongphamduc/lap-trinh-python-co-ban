import unicodedata


def bo_dau(chuoi: str) -> str:
    """Trả về chuỗi chữ thường đã bỏ dấu tiếng Việt: "Bình" -> "binh"."""
    chuoi = chuoi.lower().replace("đ", "d")
    tach = unicodedata.normalize("NFD", chuoi)  # tách chữ cái và dấu
    return "".join(c for c in tach if unicodedata.category(c) != "Mn")
