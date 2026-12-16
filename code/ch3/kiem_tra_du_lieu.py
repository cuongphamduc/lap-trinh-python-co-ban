import re

MAU_MA_SV = r"[BN]\d{2}[A-Z]{4}\d{3}"
MAU_DIEN_THOAI = r"0\d{9}"
MAU_EMAIL = r"[\w.]+@[\w.]+\.\w+"


def hop_le(mau: str, gia_tri: str) -> bool:
    return re.fullmatch(mau, gia_tri) is not None


du_lieu = [
    (MAU_MA_SV, "B24DCCN001"), (MAU_MA_SV, "b24dccn001"),
    (MAU_DIEN_THOAI, "0912345678"), (MAU_DIEN_THOAI, "091-234-5678"),
    (MAU_EMAIL, "an.nv@stu.ptit.edu.vn"), (MAU_EMAIL, "an.nv@ptit"),
]
for mau, gia_tri in du_lieu:
    ket_qua = "hợp lệ" if hop_le(mau, gia_tri) else "KHÔNG hợp lệ"
    print(f"{gia_tri:<24}{ket_qua}")
