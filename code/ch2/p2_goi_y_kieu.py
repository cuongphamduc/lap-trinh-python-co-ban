def gap_doi(x: int) -> int:
    return x * 2


print(gap_doi(21))
print(gap_doi("ha"))       # sai kiểu so với gợi ý nhưng Python vẫn chạy


def diem_trung_binh(ds_diem: list[float]) -> float | None:
    """Trả về điểm trung bình, hoặc None nếu danh sách rỗng."""
    if len(ds_diem) == 0:
        return None
    return sum(ds_diem) / len(ds_diem)


print(diem_trung_binh([8.0, 6.5, 9.0]))
print(diem_trung_binh([]))
