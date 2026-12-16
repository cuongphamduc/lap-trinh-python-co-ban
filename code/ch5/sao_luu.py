"""Sao lưu một thư mục thành tệp zip có ngày tháng trong tên."""
import os
import shutil
from datetime import date


def thong_ke(thu_muc: str) -> tuple[int, int]:
    """Trả về (số tệp, tổng số byte) của cả cây thư mục."""
    so_tep = 0
    tong = 0
    for goc, _, cac_tep in os.walk(thu_muc):
        for ten in cac_tep:
            tong += os.path.getsize(os.path.join(goc, ten))
            so_tep += 1
    return so_tep, tong


def sao_luu(thu_muc: str, noi_luu: str = "sao_luu") -> str:
    """Nén thu_muc thành <noi_luu>/<tên>_<năm-tháng-ngày>.zip."""
    if not os.path.isdir(thu_muc):
        raise NotADirectoryError(f"Không có thư mục {thu_muc!r}")
    os.makedirs(noi_luu, exist_ok=True)
    cha, ten = os.path.split(os.path.abspath(thu_muc))
    ten_nen = os.path.join(noi_luu, f"{ten}_{date.today():%Y-%m-%d}")
    return shutil.make_archive(ten_nen, "zip", root_dir=cha, base_dir=ten)


if __name__ == "__main__":
    so_tep, tong = thong_ke("tai_ve")
    print(f"Thư mục tai_ve: {so_tep} tệp, {tong} byte")
    tep_nen = sao_luu("tai_ve")
    print("Đã sao lưu vào", os.path.relpath(tep_nen))
    print("Các bản sao lưu hiện có:", sorted(os.listdir("sao_luu")))
