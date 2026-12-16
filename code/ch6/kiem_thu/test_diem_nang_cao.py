import pytest

from diem import diem_trung_binh, doc_bang_diem, luu_bang_diem, xep_loai


def test_danh_sach_rong_thi_bao_loi():
    with pytest.raises(ValueError):
        diem_trung_binh([])


def test_diem_am_thi_bao_loi_ro_rang():
    with pytest.raises(ValueError, match="không hợp lệ"):
        xep_loai(-1)


def test_trung_binh_so_thuc():
    assert diem_trung_binh([0.1, 0.2]) == pytest.approx(0.15)


@pytest.mark.parametrize(
    ("diem", "mong_doi"),
    [
        (10, "Giỏi"),
        (8, "Giỏi"),
        (7.9, "Khá"),
        (6.5, "Khá"),
        (6.4, "Trung bình"),
        (5, "Trung bình"),
        (4.9, "Yếu"),
        (0, "Yếu"),
    ],
)
def test_xep_loai_tai_cac_nguong(diem, mong_doi):
    assert xep_loai(diem) == mong_doi


def test_luu_roi_doc_lai(tmp_path):
    tep = tmp_path / "bang_diem.json"
    bang_diem = {"B24DCCN001": 8.5, "B24DCCN002": 7.0}

    luu_bang_diem(bang_diem, tep)

    assert tep.exists()
    assert doc_bang_diem(tep) == bang_diem


def test_doc_tep_chua_ton_tai(tmp_path):
    assert doc_bang_diem(tmp_path / "khong_co.json") == {}
