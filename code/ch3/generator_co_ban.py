def dem_nguoc(n: int):
    """Sinh lần lượt n, n-1, ..., 1."""
    print("  (bắt đầu)")
    while n > 0:
        yield n
        n -= 1
    print("  (kết thúc)")


g = dem_nguoc(3)
print("Đã tạo generator:", type(g).__name__)
print(next(g))
print(next(g))
for so in g:            # duyệt nốt phần còn lại
    print(so)


def doc_diem(cac_dong):
    """Sinh từng điểm hợp lệ từ các dòng văn bản, bỏ qua dòng hỏng."""
    for dong in cac_dong:
        dong = dong.strip()
        if dong.replace(".", "", 1).isdigit():
            yield float(dong)


du_lieu = ["8.5\n", "bảy\n", " 9\n", "\n", "6.25\n"]
print(list(doc_diem(du_lieu)), sum(doc_diem(du_lieu)))
