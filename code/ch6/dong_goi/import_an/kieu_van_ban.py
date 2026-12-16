def dinh_dang(diem: dict[str, float]) -> str:
    return "\n".join(f"{ten:<16}{d:>5.1f}" for ten, d in diem.items())
