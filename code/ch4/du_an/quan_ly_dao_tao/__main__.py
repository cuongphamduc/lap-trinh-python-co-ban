"""Điểm bắt đầu khi chạy: python -m quan_ly_dao_tao"""

from quan_ly_dao_tao import LopHoc, SinhVien, __version__
from quan_ly_dao_tao.luu_tru.kho_json import luu_lop, nap_lop
from quan_ly_dao_tao.ngoai_le import LoiQuanLy


def main() -> None:
    print(f"Quản lý đào tạo, phiên bản {__version__}")
    lop = LopHoc("D24CQCN01-B")
    lop.them(SinhVien("B24DCCN001", "Nguyễn Văn An", 2006, [8.0, 7.5, 9.0]))
    lop.them(SinhVien("B24DCCN002", "Trần Thị Bình", 2006, [6.5, 7.0]))
    try:
        lop.them(SinhVien("B24DCCN001", "Lê Hoàng Dũng", 2005))
    except LoiQuanLy as loi:
        print("Lỗi:", loi)

    luu_lop(lop, "lop_hoc.json")
    lop_moi = nap_lop("lop_hoc.json")
    for sv in lop_moi.xep_hang():
        print(f"{sv.ma_sv}  {sv.ho_ten:15} {sv.diem_tb:.2f}",
              sv.xep_loai())


if __name__ == "__main__":
    main()
