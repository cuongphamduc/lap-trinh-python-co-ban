import json

import pytest

from qlsv.kho_du_lieu import KhongTimThay, KhoSinhVien, TrungMaSinhVien
from qlsv.mo_hinh import SinhVien


@pytest.fixture
def kho():
    """Kho trong bộ nhớ có sẵn ba sinh viên; tự đóng sau mỗi phép thử."""
    kho = KhoSinhVien(":memory:")
    kho.them(
        SinhVien("B24DCCN001", "Nguyễn Văn An", "D24CQCN01", 2006, 8.5)
    )
    kho.them(
        SinhVien("B24DCCN002", "Trần Thị Bình", "D24CQCN01", 2006, 7.0)
    )
    kho.them(SinhVien("B24DCAT003", "Lê Minh Châu", "D24CQAT01", 2005, 9.2))
    yield kho
    kho.dong()


def test_them_va_lay(kho):
    assert kho.dem() == 3
    sv = kho.lay("B24DCCN002")
    assert sv.ho_ten == "Trần Thị Bình"
    assert sv.xep_loai == "Khá"


def test_lay_ma_khong_ton_tai(kho):
    assert kho.lay("KHONGCO") is None


def test_them_trung_ma(kho):
    trung = SinhVien("B24DCCN001", "Người Khác", "D24CQCN02", 2006, 5.0)
    with pytest.raises(TrungMaSinhVien):
        kho.them(trung)
    assert kho.dem() == 3
    assert kho.lay("B24DCCN001").ho_ten == "Nguyễn Văn An"


def test_sua(kho):
    sv = kho.lay("B24DCCN001")
    sv.diem_tb = 9.5
    kho.sua(sv)
    assert kho.lay("B24DCCN001").diem_tb == 9.5


def test_sua_ma_khong_ton_tai(kho):
    with pytest.raises(KhongTimThay):
        kho.sua(SinhVien("KHONGCO", "Ai Đó", "D24CQCN01", 2006, 5.0))


def test_xoa(kho):
    kho.xoa("B24DCCN002")
    assert kho.dem() == 2
    assert kho.lay("B24DCCN002") is None
    with pytest.raises(KhongTimThay):
        kho.xoa("B24DCCN002")


@pytest.mark.parametrize(
    ("tu_khoa", "lop", "so_ket_qua"),
    [
        ("", "", 3),
        ("an", "", 1),
        ("CN00", "", 2),
        ("", "D24CQAT01", 1),
        ("bình", "D24CQAT01", 0),
        ("không có ai", "", 0),
    ],
)
def test_tim(kho, tu_khoa, lop, so_ket_qua):
    assert len(kho.tim(tu_khoa, lop)) == so_ket_qua


def test_tim_khong_bi_chen_sql(kho):
    assert kho.tim("' OR '1'='1") == []


def test_cac_lop(kho):
    assert kho.cac_lop() == ["D24CQAT01", "D24CQCN01"]


def test_du_lieu_con_sau_khi_mo_lai(tmp_path):
    tep = tmp_path / "sv.db"
    kho = KhoSinhVien(tep)
    kho.them(
        SinhVien("B24DCCN001", "Nguyễn Văn An", "D24CQCN01", 2006, 8.5)
    )
    kho.dong()

    kho_moi = KhoSinhVien(tep)
    assert kho_moi.dem() == 1
    kho_moi.dong()


def test_xuat_roi_nhap_csv(kho, tmp_path):
    tep = tmp_path / "sv.csv"
    assert kho.xuat_csv(tep) == 3

    kho_moi = KhoSinhVien()
    so_them, cac_loi = kho_moi.nhap_csv(tep)
    assert (so_them, cac_loi) == (3, [])
    assert kho_moi.tat_ca() == kho.tat_ca()


def test_nhap_csv_bo_qua_dong_loi(kho, tmp_path):
    tep = tmp_path / "moi.csv"
    tep.write_text(
        "ma_sv,ho_ten,lop,nam_sinh,diem_tb\n"
        "B24DCCN010,Phạm Quốc Dũng,D24CQCN02,2006,6.0\n"
        "B24DCCN001,Trùng Mã,D24CQCN02,2006,6.0\n"
        "B24DCCN011,Điểm Sai,D24CQCN02,2006,mười\n",
        encoding="utf-8",
    )
    so_them, cac_loi = kho.nhap_csv(tep)
    assert so_them == 1
    assert len(cac_loi) == 2
    assert cac_loi[0].startswith("Dòng 3")
    assert kho.dem() == 4


def test_xuat_json(kho, tmp_path):
    tep = tmp_path / "sv.json"
    kho.xuat_json(tep)
    du_lieu = json.loads(tep.read_text(encoding="utf-8"))
    assert [sv["ma_sv"] for sv in du_lieu] == [
        "B24DCAT003",
        "B24DCCN001",
        "B24DCCN002",
    ]
    assert du_lieu[1]["ho_ten"] == "Nguyễn Văn An"
