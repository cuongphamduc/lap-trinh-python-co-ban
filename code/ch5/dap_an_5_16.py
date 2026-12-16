"""Bài 5.16: tìm các tệp lớn nhất trong một cây thư mục bằng os.walk."""
import os


def tep_lon_nhat(thu_muc: str, n: int = 5) -> list[tuple[int, str]]:
    """Trả về n cặp (số byte, đường dẫn) của các tệp lớn nhất."""
    ds = []
    for goc, _, cac_tep in os.walk(thu_muc):
        for ten in cac_tep:
            duong_dan = os.path.join(goc, ten)
            ds.append((os.path.getsize(duong_dan), duong_dan))
    return sorted(ds, reverse=True)[:n]


def dinh_dang(so_byte: int) -> str:
    """Đổi số byte sang chuỗi dễ đọc: B, KB, MB hoặc GB."""
    kich_thuoc = float(so_byte)
    for don_vi in ("B", "KB", "MB"):
        if kich_thuoc < 1024:
            return f"{kich_thuoc:.1f} {don_vi}"
        kich_thuoc /= 1024
    return f"{kich_thuoc:.1f} GB"


if __name__ == "__main__":
    for so_byte, duong_dan in tep_lon_nhat("tai_ve", 3):
        print(f"{dinh_dang(so_byte):>10}  {duong_dan}")
