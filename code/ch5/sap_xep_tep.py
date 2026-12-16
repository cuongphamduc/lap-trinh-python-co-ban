"""Sắp xếp các tệp trong một thư mục vào thư mục con theo loại tệp."""
import shutil
from pathlib import Path

NHOM = {
    "tai_lieu": {".pdf", ".docx", ".txt"},
    "hinh_anh": {".jpg", ".png"},
    "ma_nguon": {".py"},
    "du_lieu": {".csv", ".json"},
}


def tim_nhom(duoi: str) -> str:
    """Trả về tên nhóm ứng với phần mở rộng, mặc định là 'khac'."""
    for ten_nhom, cac_duoi in NHOM.items():
        if duoi.lower() in cac_duoi:
            return ten_nhom
    return "khac"


def sap_xep(thu_muc: Path) -> dict[str, int]:
    """Chuyển từng tệp vào thư mục con theo nhóm; trả về số tệp mỗi nhóm."""
    dem: dict[str, int] = {}
    for tep in sorted(thu_muc.iterdir()):
        if not tep.is_file():
            continue                    # bỏ qua thư mục con đã có
        nhom = tim_nhom(tep.suffix)
        dich = thu_muc / nhom
        dich.mkdir(exist_ok=True)
        shutil.move(tep, dich / tep.name)
        dem[nhom] = dem.get(nhom, 0) + 1
    return dem


if __name__ == "__main__":
    ket_qua = sap_xep(Path("tai_ve"))
    for nhom, so_tep in sorted(ket_qua.items()):
        print(f"{nhom:<10} {so_tep} tệp")
    print("Cây thư mục sau khi sắp xếp:")
    for p in sorted(Path("tai_ve").rglob("*")):
        cap = len(p.relative_to("tai_ve").parts) - 1
        print("    " * cap + p.name + ("/" if p.is_dir() else ""))
