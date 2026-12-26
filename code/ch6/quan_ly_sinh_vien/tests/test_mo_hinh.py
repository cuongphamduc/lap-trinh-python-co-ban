import pytest

from qlsv.mo_hinh import DuLieuKhongHopLe, SinhVien, thong_ke


def tao_sv(**thay_doi) -> SinhVien:
    """Tạo một sinh viên hợp lệ, cho phép ghi đè vài trường khi cần."""
    mac_dinh = {
        "ma_sv": "B24DCCN001",
        "ho_ten": "Nguyễn Văn An",
        "lop": "D24CQCN01",
        "nam_sinh": 2006,
        "diem_tb": 8.5,
    }
    return SinhVien(**(mac_dinh | thay_doi))


def test_chuan_hoa_du_lieu():
    sv = tao_sv(
        ma_sv=" b24dccn001 ", ho_ten="  nguyễn   văn an ", lop="d24cqcn01"
    )
    assert sv.ma_sv == "B24DCCN001"
    assert sv.ho_ten == "nguyễn văn an"
    assert sv.lop == "D24CQCN01"


@pytest.mark.parametrize(
    ("truong", "gia_tri"),
    [
        ("ma_sv", ""),
        ("ma_sv", "B24 001"),
        ("ho_ten", "   "),
        ("lop", ""),
        ("nam_sinh", 1900),
        ("nam_sinh", 2100),
        ("diem_tb", -0.5),
        ("diem_tb", 10.1),
    ],
)
def test_du_lieu_sai_thi_bao_loi(truong, gia_tri):
    with pytest.raises(DuLieuKhongHopLe):
        tao_sv(**{truong: gia_tri})


@pytest.mark.parametrize(
    ("diem", "mong_doi"),
    [
        (10, "Xuất sắc"),
        (9, "Xuất sắc"),
        (8.9, "Giỏi"),
        (8, "Giỏi"),
        (7.9, "Khá"),
        (7, "Khá"),
        (6.9, "Trung bình"),
        (5, "Trung bình"),
        (4.9, "Yếu"),
        (4, "Yếu"),
        (3.9, "Kém"),
        (0, "Kém"),
    ],
)
def test_xep_loai(diem, mong_doi):
    assert tao_sv(diem_tb=diem).xep_loai == mong_doi


def test_ten_goi_la_tu_cuoi():
    assert tao_sv(ho_ten="Trần Thị Bình").ten == "Bình"


def test_tu_dict_chuyen_kieu_tu_chuoi():
    sv = SinhVien.tu_dict(
        {
            "ma_sv": "B24DCCN002",
            "ho_ten": "Trần Thị Bình",
            "lop": "D24CQCN01",
            "nam_sinh": "2006",
            "diem_tb": "7.0",
        }
    )
    assert sv == tao_sv(
        ma_sv="B24DCCN002", ho_ten="Trần Thị Bình", diem_tb=7.0
    )


def test_tu_dict_thieu_truong():
    with pytest.raises(DuLieuKhongHopLe, match="Thiếu trường"):
        SinhVien.tu_dict({"ma_sv": "B24DCCN002"})


def test_tu_dict_diem_khong_phai_so():
    du_lieu = tao_sv().thanh_dict() | {"diem_tb": "tám rưỡi"}
    with pytest.raises(DuLieuKhongHopLe, match="phải là số"):
        SinhVien.tu_dict(du_lieu)


def test_thong_ke_danh_sach_rong():
    ket_qua = thong_ke([])
    assert ket_qua.si_so == 0
    assert ket_qua.cao_nhat is None
    assert ket_qua.ti_le_dat == 0


def test_thong_ke():
    ds = [
        tao_sv(ma_sv="SV1", diem_tb=9.0),
        tao_sv(ma_sv="SV2", diem_tb=7.0),
        tao_sv(ma_sv="SV3", diem_tb=4.5),
        tao_sv(ma_sv="SV4", diem_tb=3.5),
    ]
    ket_qua = thong_ke(ds)
    assert ket_qua.si_so == 4
    assert ket_qua.diem_tb == pytest.approx(6.0)
    assert ket_qua.cao_nhat.ma_sv == "SV1"
    assert ket_qua.thap_nhat.ma_sv == "SV4"
    assert ket_qua.theo_xep_loai["Khá"] == 1
    assert ket_qua.theo_xep_loai["Giỏi"] == 0
    assert ket_qua.ti_le_dat == pytest.approx(50.0)
