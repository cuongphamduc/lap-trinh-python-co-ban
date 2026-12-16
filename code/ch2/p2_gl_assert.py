def quy_doi_thang_4(diem: float) -> float:
    assert 0 <= diem <= 10, f"điểm thang 10 không hợp lệ: {diem}"
    return diem * 0.4


print(quy_doi_thang_4(8.5))
print(quy_doi_thang_4(85))
