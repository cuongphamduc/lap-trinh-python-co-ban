def tinh_tien_dien(so_kwh: float) -> float:
    """Tính tiền điện theo ba bậc giả định của đề bài (đồng)."""
    if so_kwh < 0:
        raise ValueError("Số kWh không được âm")
    if so_kwh <= 100:
        return so_kwh * 2000
    if so_kwh <= 300:
        return 100 * 2000 + (so_kwh - 100) * 2500
    return 100 * 2000 + 200 * 2500 + (so_kwh - 300) * 3000


for so_kwh in [80, 250, 420]:
    print(f"{so_kwh} kWh: {tinh_tien_dien(so_kwh):,.0f} đồng")
