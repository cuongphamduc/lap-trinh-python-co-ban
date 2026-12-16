import pytest

from bmi_logic import phan_loai, tinh_bmi


def test_tinh_bmi():
    assert tinh_bmi(60, 1.65) == pytest.approx(22.04, abs=0.01)


@pytest.mark.parametrize(
    ("can_nang", "chieu_cao"), [(0, 1.7), (-5, 1.7), (60, 0), (60, -1.6)]
)
def test_so_lieu_khong_duong_thi_bao_loi(can_nang, chieu_cao):
    with pytest.raises(ValueError):
        tinh_bmi(can_nang, chieu_cao)


@pytest.mark.parametrize(
    ("bmi", "mong_doi"),
    [
        (18.4, "Thiếu cân"),
        (18.5, "Bình thường"),
        (24.9, "Bình thường"),
        (25, "Thừa cân"),
        (29.9, "Thừa cân"),
        (30, "Béo phì"),
    ],
)
def test_phan_loai_tai_cac_nguong(bmi, mong_doi):
    assert phan_loai(bmi) == mong_doi
