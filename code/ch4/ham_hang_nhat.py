def binh_phuong(x: float) -> float:
    return x * x


def ap_dung(ham, day_so: list[float]) -> list[float]:
    """Gọi ham với từng phần tử của day_so."""
    return [ham(x) for x in day_so]


f = binh_phuong                    # không có ngoặc: gán chính đối tượng hàm
print(f(5), f.__name__, f is binh_phuong)

print(ap_dung(binh_phuong, [1, 2, 3]))     # truyền hàm làm đối số
print(ap_dung(abs, [-1, 2, -3]))

phep_toan = {"bp": binh_phuong, "tri": abs}    # cất hàm trong từ điển
print(phep_toan["tri"](-7))
