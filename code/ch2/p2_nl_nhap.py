def nhap_diem(loi_nhac: str) -> float:
    """Yêu cầu nhập đến khi nhận được một điểm hợp lệ trong [0, 10]."""
    while True:
        chuoi = input(loi_nhac)
        try:
            diem = float(chuoi)
        except ValueError:
            print("  Lỗi: hãy nhập một số, ví dụ 7.5")
            continue
        if 0 <= diem <= 10:
            return diem
        print("  Lỗi: điểm phải nằm trong khoảng từ 0 đến 10")


diem_gk = nhap_diem("Điểm giữa kỳ: ")
diem_ck = nhap_diem("Điểm cuối kỳ: ")
print(f"Điểm tổng hợp: {0.4 * diem_gk + 0.6 * diem_ck:.1f}")
