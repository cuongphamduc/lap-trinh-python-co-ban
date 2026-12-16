from diem import diem_trung_binh, xep_loai


def test_trung_binh_hai_diem():
    assert diem_trung_binh([8, 6]) == 7


def test_trung_binh_mot_diem():
    assert diem_trung_binh([9.5]) == 9.5


def test_xep_loai_gioi():
    assert xep_loai(9) == "Giỏi"
    assert xep_loai(8) == "Giỏi"


def test_xep_loai_yeu():
    assert xep_loai(3) == "Yếu"
