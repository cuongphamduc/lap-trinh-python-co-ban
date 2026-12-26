import numpy as np
np.__version__
a = np.array([7.5, 8.0, 6.5, 9.0])
a
type(a)
a.ndim, a.shape, a.size, a.dtype
# --- haichieu
diem = np.array([[9, 8.0, 7.5],
                 [10, 6.5, 8.0],
                 [7, 5.0, 4.5],
                 [10, 9.0, 9.5],
                 [8, 7.0, 6.0]])
diem
diem.ndim, diem.shape, diem.size, diem.dtype
# --- dtype
np.array([1, 2, 3]).dtype
np.array([1, 2.5, 3]).dtype
np.array([1, 2, 3], dtype=np.float64)
np.array([[1, 2, 3], [4, 5]])
# --- tao
np.arange(0, 10, 2)
np.linspace(0, 1, 5)
np.zeros(4)
np.ones((2, 3), dtype=int)
np.full((2, 2), 7.5)
np.eye(3, dtype=int)
rng = np.random.default_rng(42)
rng.integers(1, 7, size=8)
rng.random(3)
rng.normal(7.0, 1.5, size=(2, 3))
# --- chiso
diem[0, 2]
diem[3]
diem[-1, 0]
diem[:, 2]
diem[1:3, :2]
diem[::2, 1:]
diem[[0, 3], 2]
diem[5, 0]
# --- view
hang_dau = diem[0]
hang_dau[0] = 0
diem[0]
diem[0, 0] = 9
ban_sao = diem[0].copy()
# --- vector
a + 1
a * 2
a ** 2
a > 7
b = np.array([0.5, 0.0, 1.0, -1.0])
a + b
np.sqrt(a)
np.round(a * 1.07, 1)
np.clip(a + 1.5, 0, 10)
# --- solist
[7.5, 8.0] * 2
[7.5, 8.0] + 1
# --- broadcasting
he_so = np.array([0.1, 0.3, 0.6])
diem * he_so
tong_ket = (diem * he_so).sum(axis=1)
tong_ket
diem @ he_so
diem + np.array([1, 2])
# --- axis
diem.mean()
diem.max(), diem.min()
diem.mean(axis=0)
diem.mean(axis=1)
diem.max(axis=0)
diem.argmax(axis=0)
np.median(diem[:, 2]), diem[:, 2].std()
np.sort(tong_ket)[::-1]
tong_ket.argsort()[::-1]
# --- matna
ten = np.array(["An", "Bình", "Chi", "Dũng", "Giang"])
mat_na = tong_ket >= 7
mat_na
ten[mat_na]
tong_ket[mat_na]
mat_na.sum(), mat_na.mean()
ten[(tong_ket >= 6) & (tong_ket < 8)]
np.where(tong_ket >= 7, "Từ khá", "Dưới khá")
d2 = diem.copy()
d2[d2 < 5] = 5
d2[2]
# --- reshape
m = np.arange(12)
m
m.reshape(3, 4)
m.reshape(2, -1)
m.reshape(5, 3)
diem.T.shape
diem.flatten()[:6]
