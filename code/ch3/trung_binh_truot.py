from collections import deque

nhiet_do = [29.5, 31.0, 33.5, 32.0, 28.0, 27.5, 30.0]
cua_so = deque(maxlen=3)

for ngay, t in enumerate(nhiet_do, start=1):
    cua_so.append(t)
    tb = sum(cua_so) / len(cua_so)
    print(f"Ngày {ngay}: {t:>4} | cửa sổ {list(cua_so)} | TB {tb:.1f}")
