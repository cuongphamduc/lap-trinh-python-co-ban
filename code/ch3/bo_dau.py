import unicodedata


def bo_dau(van_ban: str) -> str:
    """Bỏ dấu tiếng Việt: 'Trường Đại học' -> 'Truong Dai hoc'."""
    van_ban = van_ban.replace("đ", "d").replace("Đ", "D")
    tach = unicodedata.normalize("NFD", van_ban)
    return "".join(c for c in tach if unicodedata.category(c) != "Mn")


print(bo_dau("Học viện Công nghệ Bưu chính Viễn thông"))
ho_ten = "Đỗ Quang Minh"
print(bo_dau(ho_ten).lower().replace(" ", ".") + "@example.edu.vn")
