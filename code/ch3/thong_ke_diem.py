def thong_ke(diem: list[float]) -> tuple[float, float, float]:
    """Trả về (điểm thấp nhất, điểm cao nhất, điểm trung bình)."""
    return min(diem), max(diem), sum(diem) / len(diem)


diem_lop = [8.5, 7.0, 9.0, 6.5, 4.0]
ket_qua = thong_ke(diem_lop)
print(ket_qua)

thap, cao, tb = thong_ke(diem_lop)
print(f"Thấp nhất {thap}, cao nhất {cao}, trung bình {tb:.2f}")

thuong, du = divmod(47, 5)      # hàm dựng sẵn cũng trả về bộ
print(f"47 chia 5 được {thuong}, dư {du}")
