import numpy as np

rng = np.random.default_rng(2026)
tong = rng.integers(1, 7, size=(100_000, 2)).sum(axis=1)

for t in range(2, 13):
    ly_thuyet = (6 - abs(t - 7)) / 36
    print(f"{t:>2}: {np.mean(tong == t):.4f} (lý thuyết {ly_thuyet:.4f})")
