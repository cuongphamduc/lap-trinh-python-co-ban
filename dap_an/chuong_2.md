# Gợi ý đáp án – Chương 2

**Câu hỏi ôn tập**

**Câu 1.** Chương trình in `Đạt`. Các điều kiện được xét từ trên xuống và chỉ nhánh đầu tiên đúng được thực hiện: 8.5 >= 4.0 đã đúng nên nhánh `elif diem >= 8.5` không bao giờ được xét tới. Cách sửa: đặt điều kiện chặt hơn lên trước (`if diem >= 8.5` rồi mới `elif diem >= 4.0`).

**Câu 2.** Chương trình in `9 16`. Các lượt có `i` chẵn bị `continue` bỏ qua; các lượt `i` = 1, 3, 5, 7 cộng dồn được 16; đến `i` = 9 thì điều kiện `i > 7` đúng nên `break` kết thúc vòng lặp, lúc đó `i` vẫn giữ giá trị 9.

**Câu 4.** Kết quả:

```text
trong hàm: 15
ngoài hàm: 10 None
```

Tham số `x` là biến cục bộ của hàm, chỉ trùng tên với biến toàn cục `x`; phép gán trong hàm không ảnh hưởng tới biến bên ngoài. Hàm chỉ `print` mà không `return`, nên giá trị trả về là `None`.

**Câu 5.** Chương trình in `10`. Hàm tính tổng các chữ số của `n`: `n % 10` là chữ số cuối, `n // 10` là phần còn lại. Điều kiện dừng là `n == 0`; bước đệ quy gọi lại với `n // 10`. Chuỗi lời gọi: `bi_an(2026)` → `bi_an(202)` → `bi_an(20)` → `bi_an(2)` → `bi_an(0)`, kết quả 6 + 2 + 0 + 2 + 0 = 10.

**Câu 8.** Kết quả:

```text
B C 2.0
A C None
```

Ở lời gọi thứ nhất không có ngoại lệ nên khối `else` chạy (in B); ở lời gọi thứ hai, phép chia cho 0 làm khối `except` chạy (in A). Trong cả hai trường hợp, khối `finally` vẫn chạy (in C) **trước khi** hàm thực sự trả giá trị về, dù trước đó đã gặp lệnh `return`. Sau cùng `print` bên ngoài mới in giá trị trả về.

**Bài tập**

**Bài 2.** Tách công thức vào một hàm; mỗi bậc cộng trọn tiền của các bậc trước nó:

```python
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
```

```text
80 kWh: 160,000 đồng
250 kWh: 575,000 đồng
420 kWh: 1,060,000 đồng
```

**Bài 3.** Chỉ cần thử các ước từ 2 đến căn bậc hai của `n`:

```python
def la_so_nguyen_to(n: int) -> bool:
    """Trả về True nếu n là số nguyên tố."""
    if n < 2:
        return False
    i = 2
    while i * i <= n:              # chỉ cần thử các ước đến căn bậc hai
        if n % i == 0:
            return False
        i += 1
    return True


ds = []
for so in range(1, 51):
    if la_so_nguyen_to(so):
        ds.append(so)
print(ds)
print("Có", len(ds), "số nguyên tố trong khoảng 1..50")
```

```text
[2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47]
Có 15 số nguyên tố trong khoảng 1..50
```

**Bài 5.** Hàm `key` trả về một bộ gồm hai tiêu chí: điểm lấy dấu âm (để xếp giảm dần) rồi đến tên (tăng dần):

```python
ds_sv = [
    ("Cường", 8.0), ("An", 9.0), ("Dung", 6.5),
    ("Bình", 9.0), ("Giang", 7.5),
]

# Điểm giảm dần; cùng điểm thì theo tên tăng dần
xep_hang = sorted(ds_sv, key=lambda sv: (-sv[1], sv[0]))
for thu_tu, sv in enumerate(xep_hang[:3], start=1):
    print(f"{thu_tu}. {sv[0]:<6} {sv[1]}")
```

```text
1. An     9.0
2. Bình   9.0
3. Cường  8.0
```

Sinh viên có tên dài nhất: `max(ds_sv, key=lambda sv: len(sv[0]))`.

**Bài 6c.** Muốn chuyển `n` đĩa từ cọc nguồn sang cọc đích: chuyển `n - 1` đĩa trên cùng sang cọc trung gian, chuyển đĩa lớn nhất sang cọc đích, rồi chuyển `n - 1` đĩa từ cọc trung gian sang cọc đích.

```python
def chuyen_dia(n: int, nguon: str, dich: str, trung_gian: str) -> int:
    """In các bước chuyển n đĩa từ nguồn sang đích; trả về số bước."""
    if n == 0:                                    # điều kiện dừng
        return 0
    so_buoc = chuyen_dia(n - 1, nguon, trung_gian, dich)
    print(f"Chuyển đĩa {n}: {nguon} -> {dich}")
    so_buoc += 1
    so_buoc += chuyen_dia(n - 1, trung_gian, dich, nguon)
    return so_buoc


print("Tổng số bước:", chuyen_dia(3, "A", "C", "B"))
```

```text
Chuyển đĩa 1: A -> C
Chuyển đĩa 2: A -> B
Chuyển đĩa 1: C -> B
Chuyển đĩa 3: A -> C
Chuyển đĩa 1: B -> A
Chuyển đĩa 2: B -> C
Chuyển đĩa 1: A -> C
Tổng số bước: 7
```

**Bài 8.** Hàm thống kê chỉ tính toán và trả về kết quả; việc bắt `FileNotFoundError` đặt ở nơi gọi:

```python
from pathlib import Path


def thong_ke_tep(ten_tep: str) -> tuple[int, int, int]:
    """Trả về (số dòng, số từ, số ký tự) của một tệp văn bản."""
    noi_dung = Path(ten_tep).read_text(encoding="utf-8")
    so_dong = len(noi_dung.splitlines())
    so_tu = len(noi_dung.split())
    return so_dong, so_tu, len(noi_dung)


for ten_tep in ["bai_tho.txt", "khong_co.txt"]:
    try:
        so_dong, so_tu, so_ky_tu = thong_ke_tep(ten_tep)
    except FileNotFoundError:
        print(f"{ten_tep}: không tìm thấy tệp")
    else:
        print(f"{ten_tep}: {so_dong} dòng, {so_tu} từ, {so_ky_tu} ký tự")
```

```text
bai_tho.txt: 4 dòng, 20 từ, 94 ký tự
khong_co.txt: không tìm thấy tệp
```

**Bài 11.** Chương trình có năm lỗi, lộ ra lần lượt sau mỗi lần sửa và chạy lại:

1. Lỗi cú pháp: thiếu dấu hai chấm sau `if ds[i] > cao_nhat` (`SyntaxError: expected ':'`).
2. Lỗi thực thi: các dòng đọc từ tệp là chuỗi, so sánh chuỗi với số gây `TypeError`; sửa bằng `float(dong)`.
3. Lỗi thực thi: nối chuỗi với số thực ở lệnh `print` gây `TypeError`; sửa bằng f-string.
4. Lỗi logic: `range(len(ds) - 1)` bỏ sót phần tử cuối, nên với dữ liệu đã cho chương trình in 8.5 thay vì 9.5.
5. Lỗi tiềm ẩn: khởi tạo `cao_nhat = 0` sẽ sai nếu mọi điểm đều âm (ví dụ với dữ liệu nhiệt độ), và thiếu `encoding="utf-8"` khi mở tệp.

```python
def doc_diem(ten_tep):
    ds = []
    with open(ten_tep, encoding="utf-8") as tep:
        for dong in tep:
            ds.append(float(dong))            # đổi chuỗi thành số
    return ds


def diem_cao_nhat(ds):
    cao_nhat = ds[0]
    for i in range(len(ds)):                  # duyệt đủ mọi phần tử
        if ds[i] > cao_nhat:                  # thêm dấu hai chấm
            cao_nhat = ds[i]
    return cao_nhat


assert diem_cao_nhat([8.5, 7.0, 9.5]) == 9.5
print(f"Điểm cao nhất: {diem_cao_nhat(doc_diem('diem.txt'))}")
```

```text
Điểm cao nhất: 9.5
```
