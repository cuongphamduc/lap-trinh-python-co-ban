# Gợi ý đáp án – Chương 4

**Câu hỏi ôn tập**

**Câu 2.** `self` là đối tượng đang được gọi phương thức. Lời gọi `sv.chao()` được Python chuyển thành `SinhVien.chao(sv)`, tức là luôn có một đối số (chính `sv`) được truyền vào. Phương thức khai báo `def chao():` không nhận tham số nào nên Python báo "takes 0 positional arguments but 1 was given". Cách sửa: `def chao(self):`.

**Câu 3.** Kết quả in ra: `10 2 2 1 2`. Thuộc tính lớp `tong` được tăng lên mỗi lần tạo đối tượng nên sau hai lần tạo có giá trị 2; `so_thu_tu` là thuộc tính thể hiện, lần lượt bằng 1 và 2. Lệnh `a.tong = 10` không sửa thuộc tính lớp mà tạo một thuộc tính thể hiện tên `tong` cho riêng `a`, che mất thuộc tính lớp; `b.tong` và `BoDem.tong` vẫn là 2.

**Câu 4.** `__str__` trả về chuỗi thân thiện cho người dùng (dùng bởi `print`, `str`, f-string); `__repr__` trả về chuỗi rõ ràng cho lập trình viên (dùng trong REPL, khi in danh sách chứa đối tượng, khi gỡ lỗi). Nếu lớp chỉ có `__repr__` thì `print(doi_tuong)` dùng luôn `__repr__`.

**Câu 5.** (a) `Xe` *có một* `DongCo`: kết hợp. (b) `XeMay` *là một* `Xe`: kế thừa. (c) `ThuVien` *có nhiều* `Sach`: kết hợp. (d) `SachDienTu` *là một* `Sach`: kế thừa.

**Câu 9.** Kết quả: `XIN CHÀO AN` và `boc`. Dòng `@in_hoa` tương đương với lệnh `chao = in_hoa(chao)` đặt ngay sau định nghĩa hàm `chao`. Tên hàm in ra là `boc` vì decorator không dùng `functools.wraps`.

**Bài tập**

**Bài 3.** Quy đổi mọi thứ về tổng số giây giúp các phép so sánh và phép cộng trở nên đơn giản; `divmod` tách lại giờ, phút, giây khi khởi tạo.

```python
class ThoiGian:
    def __init__(self, gio: int = 0, phut: int = 0, giay: int = 0) -> None:
        tong = gio * 3600 + phut * 60 + giay
        self.gio, con_lai = divmod(tong, 3600)     # tự xử lý nhớ
        self.phut, self.giay = divmod(con_lai, 60)

    def tong_giay(self) -> int:
        return self.gio * 3600 + self.phut * 60 + self.giay

    def __str__(self) -> str:
        return f"{self.gio:02}:{self.phut:02}:{self.giay:02}"

    __repr__ = __str__

    def __eq__(self, khac: object) -> bool:
        if not isinstance(khac, ThoiGian):
            return NotImplemented
        return self.tong_giay() == khac.tong_giay()

    def __lt__(self, khac: ThoiGian) -> bool:
        return self.tong_giay() < khac.tong_giay()

    def __add__(self, khac: ThoiGian) -> ThoiGian:
        return ThoiGian(giay=self.tong_giay() + khac.tong_giay())


a = ThoiGian(1, 45, 50)
b = ThoiGian(0, 30, 15)
print(a + b, a == ThoiGian(0, 105, 50), b < a)
print(sorted([a, b, ThoiGian(1, 0, 0)]))
```

```text
02:16:05 True True
[00:30:15, 01:00:00, 01:45:50]
```

**Bài 6.** Số dư cất trong thuộc tính nội bộ `_so_du`, chỉ lộ ra qua property không có setter. Ngoại lệ riêng lưu lại số tiền còn thiếu để nơi gọi có thể thông báo cụ thể.

```python
class SoDuKhongDu(Exception):
    def __init__(self, con_thieu: int) -> None:
        super().__init__(f"Số dư không đủ, còn thiếu {con_thieu:,} đồng")
        self.con_thieu = con_thieu


class TaiKhoan:
    def __init__(self, chu: str, so_du: int = 0) -> None:
        self.chu = chu
        self._so_du = so_du

    @property
    def so_du(self) -> int:            # chỉ đọc
        return self._so_du

    def nap(self, so_tien: int) -> None:
        if so_tien <= 0:
            raise ValueError("Số tiền nạp phải dương")
        self._so_du += so_tien

    def rut(self, so_tien: int) -> None:
        if so_tien <= 0:
            raise ValueError("Số tiền rút phải dương")
        if so_tien > self._so_du:
            raise SoDuKhongDu(so_tien - self._so_du)
        self._so_du -= so_tien


tk = TaiKhoan("Nguyễn Văn An", 500_000)
tk.nap(200_000)
try:
    tk.rut(1_000_000)
except SoDuKhongDu as loi:
    print(loi, "|", loi.con_thieu)
tk.rut(300_000)
print(tk.so_du)
```

```text
Số dư không đủ, còn thiếu 300,000 đồng | 300000
400000
```

**Bài 7.** Chỉ lưu một giá trị gốc (độ C); độ F là thuộc tính tính toán có cả getter và setter, nên hai đơn vị không bao giờ lệch nhau.

```python
class NhietDo:
    def __init__(self, do_c: float = 0.0) -> None:
        self.do_c = do_c               # đi qua setter để kiểm tra

    @property
    def do_c(self) -> float:
        return self._do_c

    @do_c.setter
    def do_c(self, gia_tri: float) -> None:
        if gia_tri < -273.15:
            raise ValueError("Nhiệt độ thấp hơn độ không tuyệt đối")
        self._do_c = gia_tri

    @property
    def do_f(self) -> float:
        return self._do_c * 9 / 5 + 32

    @do_f.setter
    def do_f(self, gia_tri: float) -> None:
        self.do_c = (gia_tri - 32) * 5 / 9


t = NhietDo(25)
print(t.do_c, t.do_f)
t.do_f = 212
print(t.do_c)
try:
    t.do_c = -300
except ValueError as loi:
    print("Lỗi:", loi)
```

```text
25 77.0
100.0
Lỗi: Nhiệt độ thấp hơn độ không tuyệt đối
```

**Bài 8.** Lớp trừu tượng nêu giao diện `phi_gui_xe`; hàm tính doanh thu chỉ dựa vào giao diện đó nên không cần biết loại phương tiện.

```python
from abc import ABC, abstractmethod


class PhuongTien(ABC):
    def __init__(self, bien_so: str) -> None:
        self.bien_so = bien_so

    @abstractmethod
    def phi_gui_xe(self, so_gio: int) -> int:
        """Trả về phí gửi xe (đồng) cho so_gio giờ."""

    def mo_ta(self) -> str:
        return f"{type(self).__name__} {self.bien_so}"


class XeDap(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 2_000                           # đồng giá mỗi lượt


class XeMay(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 5_000 if so_gio <= 4 else 10_000


class OTo(PhuongTien):
    def phi_gui_xe(self, so_gio: int) -> int:
        return 25_000 * so_gio                 # tính theo giờ


def doanh_thu(luot_gui: list[tuple[PhuongTien, int]]) -> int:
    return sum(xe.phi_gui_xe(so_gio) for xe, so_gio in luot_gui)


luot_gui = [(XeDap("không biển"), 3), (XeMay("29X1-123.45"), 6),
            (OTo("30A-678.90"), 2)]
for xe, so_gio in luot_gui:
    print(f"{xe.mo_ta():22} {so_gio} giờ: {xe.phi_gui_xe(so_gio):>7,} đồng")
print(f"Doanh thu: {doanh_thu(luot_gui):,} đồng")
```

```text
XeDap không biển       3 giờ:   2,000 đồng
XeMay 29X1-123.45      6 giờ:  10,000 đồng
OTo 30A-678.90         2 giờ:  50,000 đồng
Doanh thu: 62,000 đồng
```

**Bài 10.** Số đếm được gắn làm thuộc tính của chính hàm bọc (hàm cũng là đối tượng nên có thể mang thuộc tính). Vì cái tên `fib` sau khi bọc trỏ tới hàm bọc, mọi lời gọi đệ quy cũng đi qua bộ đếm.

```python
from functools import wraps


def dem_loi_goi(ham):
    @wraps(ham)
    def boc(*args, **kwargs):
        boc.so_lan += 1
        return ham(*args, **kwargs)

    boc.so_lan = 0
    return boc


@dem_loi_goi
def fib(n: int) -> int:
    return n if n < 2 else fib(n - 1) + fib(n - 2)


print(fib(20), fib.so_lan)
```

```text
6765 21891
```
