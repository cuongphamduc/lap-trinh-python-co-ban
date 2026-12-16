def dinh_dang(diem: dict[str, float]) -> str:
    return "\n".join(f"{ten},{d}" for ten, d in diem.items())
