import time
from functools import wraps


def do_thoi_gian(ham):
    """Decorator: in ra thời gian chạy của ham."""

    @wraps(ham)                        # giữ tên và docstring của hàm gốc
    def boc(*args, **kwargs):
        bat_dau = time.perf_counter()
        ket_qua = ham(*args, **kwargs)
        thoi_gian = time.perf_counter() - bat_dau
        print(f"{ham.__name__} chạy hết {thoi_gian * 1000:.1f} ms")
        return ket_qua

    return boc


@do_thoi_gian
def tong_binh_phuong(n: int) -> int:
    """Tính tổng bình phương các số từ 1 đến n."""
    return sum(i * i for i in range(1, n + 1))


print(tong_binh_phuong(2_000_000))
print(tong_binh_phuong.__name__, "|", tong_binh_phuong.__doc__)
