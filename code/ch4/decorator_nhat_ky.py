def ghi_nhat_ky(ham):
    """Decorator: in ra lời gọi và kết quả của ham."""

    def boc(*args, **kwargs):
        print(f"[nhật ký] gọi {ham.__name__}{args}")
        ket_qua = ham(*args, **kwargs)         # gọi hàm gốc
        print(f"[nhật ký] {ham.__name__} trả về {ket_qua!r}")
        return ket_qua

    return boc


def xep_loai(diem_tb: float) -> str:
    return "Đạt" if diem_tb >= 5.0 else "Chưa đạt"


xep_loai = ghi_nhat_ky(xep_loai)       # bọc thủ công
print(xep_loai(8.7))


@ghi_nhat_ky
def tinh_tb(*diem: float) -> float:
    """Tính trung bình cộng của các điểm."""
    return sum(diem) / len(diem)


print(tinh_tb(8.0, 9.0))
print(tinh_tb.__name__, tinh_tb.__doc__)
