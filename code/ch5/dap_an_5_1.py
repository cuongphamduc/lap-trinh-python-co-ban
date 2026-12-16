import math


def giai_pt_bac_hai(a: float, b: float, c: float) -> list[float]:
    """Trả về danh sách nghiệm thực của ax^2 + bx + c = 0 (a khác 0)."""
    delta = b * b - 4 * a * c
    if math.isclose(delta, 0, abs_tol=1e-12):
        return [-b / (2 * a)]
    if delta < 0:
        return []
    can = math.sqrt(delta)
    return [(-b - can) / (2 * a), (-b + can) / (2 * a)]


for he_so in [(1, -3, 2), (1, 2, 1), (1, 0, 1)]:
    print(he_so, "->", giai_pt_bac_hai(*he_so))
