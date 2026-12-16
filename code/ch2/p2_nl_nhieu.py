def tinh_trung_binh(chuoi_tong: str, chuoi_so_sv: str) -> None:
    try:
        tong = float(chuoi_tong)
        so_sv = int(chuoi_so_sv)
        print(f"Trung bình: {tong / so_sv:.2f}")
    except ValueError as loi:
        print("Dữ liệu không phải là số:", loi)
    except ZeroDivisionError:
        print("Không thể tính trung bình khi lớp chưa có sinh viên.")


tinh_trung_binh("152.5", "20")
tinh_trung_binh("152,5", "20")
tinh_trung_binh("152.5", "hai mươi")
tinh_trung_binh("152.5", "0")
