from functools import wraps


def lap_lai(so_lan: int):
    """Tạo decorator gọi hàm so_lan lần."""

    def decorator(ham):
        @wraps(ham)
        def boc(*args, **kwargs):
            for _ in range(so_lan):
                ket_qua = ham(*args, **kwargs)
            return ket_qua

        return boc

    return decorator


@lap_lai(3)
def chao(ten: str) -> None:
    print(f"Xin chào {ten}!")


chao("An")
