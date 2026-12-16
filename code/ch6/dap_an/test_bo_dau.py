import pytest

from bo_dau import bo_dau


@pytest.mark.parametrize(
    ("goc", "mong_doi"),
    [
        ("Bình", "binh"),
        ("Đỗ Thị Hương", "do thi huong"),
        ("NGUYỄN", "nguyen"),
        ("abc 123", "abc 123"),
        ("", ""),
    ],
)
def test_bo_dau(goc, mong_doi):
    assert bo_dau(goc) == mong_doi
