# Gợi ý đáp án – Chương 5

**Câu hỏi ôn tập**

**Câu 1.** Thư viện chuẩn được cài sẵn cùng trình thông dịch, chỉ cần `import`; thư viện bên thứ ba do cộng đồng phát triển, phải cài từ PyPI vào môi trường ảo trước khi dùng. Thuộc thư viện chuẩn: `math`, `pathlib`, `sqlite3`, `argparse`. Thư viện bên thứ ba: `numpy`, `requests`, `pandas`.

**Câu 2.** Số thực được lưu bằng hữu hạn chữ số nhị phân nên `0.1 + 0.2` cho `0.30000000000000004`, phép so sánh `==` trả về `False`. Viết đúng: `if math.isclose(0.1 + 0.2, 0.3):`.

**Câu 3.** Chương trình in `01/03/2028` và `366`. Năm 2028 là năm nhuận nên tháng 2 có 29 ngày: sau ngày 27/02 ba ngày là 01/03. Khoảng từ 01/03/2027 đến 01/03/2028 chứa ngày 29/02/2028 nên dài 366 ngày.

**Câu 4.** Mỗi vòng lặp cho một bộ ba: đường dẫn thư mục đang xét, danh sách tên các thư mục con trực tiếp và danh sách tên các tệp trực tiếp. Hai danh sách chỉ chứa **tên**, nên phải ghép với đường dẫn thư mục bằng `os.path.join()` mới mở hay đo kích thước tệp được. `os.remove()` xoá một tệp; `os.rmdir()` chỉ xoá được thư mục rỗng; `shutil.rmtree()` xoá thư mục cùng toàn bộ nội dung bên trong nên phải dùng thận trọng nhất.

**Câu 6.** Kết quả:

```text
(2, 3) [5 7 9] [ 6 15]
[20 50]
[2 4 6]
```

`sum(axis=0)` cộng dọc theo các hàng nên mỗi cột còn một số; `sum(axis=1)` cộng ngang nên mỗi hàng còn một số. `a[:, 1]` là cột có chỉ số 1, tức `[2 5]`. Mặt nạ `a % 2 == 0` giữ lại các phần tử chẵn, kết quả là mảng một chiều.

**Câu 7.** `df.loc[2:4]` chọn theo nhãn và gồm cả điểm cuối nên lấy 3 hàng (nhãn 2, 3, 4); `df.iloc[2:4]` chọn theo vị trí, không gồm điểm cuối nên lấy 2 hàng (vị trí 2, 3). Toán tử `and` đòi hỏi mỗi vế là **một** giá trị đúng/sai, trong khi `df["a"] > 1` là cả một Series; `&` thì so từng cặp phần tử. Ngoặc đơn cần thiết vì `&` có độ ưu tiên cao hơn các phép so sánh.

**Câu 8.** (a) Biểu đồ đường; (b) biểu đồ tần suất; (c) biểu đồ phân tán; (d) biểu đồ cột (hoặc thanh ngang).

**Câu 10.** Chèn mã SQL là kiểu tấn công trong đó dữ liệu do người dùng nhập bị ghép vào chuỗi lệnh và được CSDL hiểu như một phần của câu lệnh. Viết an toàn: `kn.execute("DELETE FROM sinh_vien WHERE ma_sv = ?", (ma,))`.

**Bài tập**

**Bài 1.** Dùng `math.isclose` với tham số `abs_tol` để nhận biết biệt thức bằng 0 (khi so sánh với 0, phải đặt sai số tuyệt đối vì sai số tương đối mặc định không có tác dụng):

```python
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
```

```text
(1, -3, 2) -> [1.0, 2.0]
(1, 2, 1) -> [-1.0]
(1, 0, 1) -> []
```

**Bài 3.** Gom mọi tệp thành danh sách các cặp (số byte, đường dẫn) rồi sắp xếp giảm dần; bộ được so sánh theo phần tử đầu tiên nên tệp lớn nhất đứng đầu:

```python
import os


def tep_lon_nhat(thu_muc: str, n: int = 5) -> list[tuple[int, str]]:
    """Trả về n cặp (số byte, đường dẫn) của các tệp lớn nhất."""
    ds = []
    for goc, _, cac_tep in os.walk(thu_muc):
        for ten in cac_tep:
            duong_dan = os.path.join(goc, ten)
            ds.append((os.path.getsize(duong_dan), duong_dan))
    return sorted(ds, reverse=True)[:n]


def dinh_dang(so_byte: int) -> str:
    """Đổi số byte sang chuỗi dễ đọc: B, KB, MB hoặc GB."""
    kich_thuoc = float(so_byte)
    for don_vi in ("B", "KB", "MB"):
        if kich_thuoc < 1024:
            return f"{kich_thuoc:.1f} {don_vi}"
        kich_thuoc /= 1024
    return f"{kich_thuoc:.1f} GB"


if __name__ == "__main__":
    for so_byte, duong_dan in tep_lon_nhat("tai_ve", 3):
        print(f"{dinh_dang(so_byte):>10}  {duong_dan}")
```

Với thư mục `tai_ve` đã sắp xếp, chương trình in:

```text
    40.0 B  tai_ve/tai_lieu/bai_giang_c5.pdf
    37.0 B  tai_ve/tai_lieu/de_cuong.docx
    36.0 B  tai_ve/ma_nguon/bai_tap_2.py
```

**Bài 5.** Tạo mảng hình dạng `(100000, 2)` – mỗi hàng là một lần tung hai con xúc xắc – rồi cộng theo `axis=1`. Biểu thức `np.mean(tong == t)` tính tỉ lệ các lần tung có tổng bằng `t`:

```python
import numpy as np

rng = np.random.default_rng(2026)
tong = rng.integers(1, 7, size=(100_000, 2)).sum(axis=1)

for t in range(2, 13):
    ly_thuyet = (6 - abs(t - 7)) / 36
    print(f"{t:>2}: {np.mean(tong == t):.4f} (lý thuyết {ly_thuyet:.4f})")
```

```text
 2: 0.0288 (lý thuyết 0.0278)
 3: 0.0558 (lý thuyết 0.0556)
 4: 0.0832 (lý thuyết 0.0833)
 5: 0.1115 (lý thuyết 0.1111)
 6: 0.1386 (lý thuyết 0.1389)
 7: 0.1660 (lý thuyết 0.1667)
 8: 0.1409 (lý thuyết 0.1389)
 9: 0.1103 (lý thuyết 0.1111)
10: 0.0813 (lý thuyết 0.0833)
11: 0.0553 (lý thuyết 0.0556)
12: 0.0283 (lý thuyết 0.0278)
```

Tổng 7 xuất hiện nhiều nhất vì có 6 trên 36 cách tạo ra nó.

**Bài 6.**

```python
import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv")

# (a) 5 sinh viên có điểm cuối kỳ cao nhất của lớp CN03
cn03 = df[df["lop"] == "CN03"]
print(cn03.nlargest(5, "cuoi_ky")[["ho_ten", "cuoi_ky"]])

# (b) tỉ lệ đạt của từng lớp (bỏ sinh viên vắng thi)
co_diem = df.dropna(subset=["cuoi_ky"]).copy()
co_diem["dat"] = co_diem["cuoi_ky"] >= 5
print(co_diem.groupby("lop")["dat"].mean().round(2))

# (c) 3 sinh viên tiến bộ nhiều nhất
df["tien_bo"] = df["cuoi_ky"] - df["giua_ky"]
print(df.nlargest(3, "tien_bo")[["ho_ten", "giua_ky", "cuoi_ky",
                                 "tien_bo"]])
```

```text
             ho_ten  cuoi_ky
5    Vũ Hương Giang      7.0
11  Phạm Trung Kiên      7.0
17        Vũ Trà My      7.0
29     Vũ Thu Trang      6.5
8      Bùi Đức Hùng      6.0
lop
CN01    1.00
CN02    0.67
CN03    0.67
Name: dat, dtype: float64
             ho_ten  giua_ky  cuoi_ky  tien_bo
20  Nguyễn Kim Oanh      3.0      4.5      1.5
21   Bùi Tuấn Phong      8.0      9.5      1.5
24     Đỗ Như Quỳnh      7.5      9.0      1.5
```

**Bài 12 (a, b).** Kế thừa lớp `KhoSinhVien` để bổ sung phương thức mà không sửa lớp gốc:

```python
from kho_sinh_vien import KhoSinhVien, SinhVien


class KhoMoRong(KhoSinhVien):
    def top(self, n: int) -> list[SinhVien]:
        con_tro = self._kn.execute(
            """SELECT * FROM sinh_vien WHERE diem IS NOT NULL
               ORDER BY diem DESC LIMIT ?""", (n,))
        return [SinhVien(**hang) for hang in con_tro]

    def chuyen_lop(self, ma_sv: str, lop_moi: str) -> bool:
        with self._kn:
            con_tro = self._kn.execute(
                "UPDATE sinh_vien SET lop = ? WHERE ma_sv = ?",
                (lop_moi, ma_sv))
        return con_tro.rowcount == 1


kho = KhoMoRong()                       # CSDL trong bộ nhớ
kho.them_nhieu([SinhVien("SV01", "An", "CN01", 9.4),
                SinhVien("SV02", "Bình", "CN02", 4.2),
                SinhVien("SV03", "Chi", "CN03"),
                SinhVien("SV04", "Dũng", "CN01", 7.2)])
print([sv.ho_ten for sv in kho.top(2)])
print(kho.chuyen_lop("SV02", "CN01"), kho.chuyen_lop("SV99", "CN01"))
print(kho.thong_ke_theo_lop())
```

```text
['An', 'Dũng']
True False
[('CN01', 3, 6.93), ('CN03', 1, None)]
```

Lớp CN03 có điểm trung bình `None` vì sinh viên duy nhất của lớp chưa có điểm: hàm `AVG` trên toàn giá trị `NULL` trả về `NULL`.
