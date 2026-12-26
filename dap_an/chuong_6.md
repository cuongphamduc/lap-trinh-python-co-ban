# Gợi ý đáp án – Chương 6

**Câu hỏi ôn tập**

Câu 2. Thiếu `app.exec()`, vòng lặp sự kiện không được khởi động: chương trình chạy hết tệp rồi kết thúc, cửa sổ chỉ loé lên hoặc không kịp hiện. Tạo `QWidget` trước `QApplication` thì Qt dừng chương trình với thông báo `QWidget: Must construct a QApplication before a QWidget`.

Câu 4. `connect(self.luu)` truyền bản thân phương thức để Qt gọi sau, mỗi khi tín hiệu phát ra. `connect(self.luu())` gọi phương thức ngay lúc nối rồi truyền giá trị trả về (thường là `None`) cho `connect`, gây lỗi `TypeError: argument 1 has unexpected type 'NoneType'`.

Câu 5. Cả ba nút đều in `C`. Hàm lambda không ghi nhớ giá trị của `chu` lúc được tạo mà đi tìm biến `chu` lúc được gọi; khi đó vòng lặp đã kết thúc và `chu` bằng `"C"`. Cách sửa: ghi nhớ giá trị bằng tham số mặc định (tham số `_` nhận giá trị `bool` mà tín hiệu `clicked` gửi kèm):

```python
nut.clicked.connect(lambda _, c=chu: print(c))
```

Câu 7. Linter tìm chỗ đáng ngờ trong mã (tên chưa định nghĩa, import thừa...), formatter chỉ trình bày lại mã mà không đổi ý nghĩa. Lỗi `F821` không tự sửa được vì Ruff không thể biết tên đó lẽ ra là gì: gõ nhầm tên, quên import hay quên định nghĩa – chỉ người viết mới quyết định được.

Câu 8. Trượt, vì `(0.1 + 0.2) / 2` bằng `0.15000000000000002` do sai số làm tròn của số thực. Sửa khẳng định thành `assert trung_binh(0.1, 0.2) == pytest.approx(0.15)` (và thêm `import pytest`).

Câu 10. Bước phân tích của PyInstaller chỉ lần theo lệnh `import` nên không đưa tệp `giao_dien.ui` vào bản đóng gói; ngoài ra khi chạy từ bản đóng gói, tệp nằm trong thư mục tạm `sys._MEIPASS` chứ không ở thư mục hiện hành. Cần (1) chạy PyInstaller với `--add-data "giao_dien.ui:."` và (2) mở tệp qua hàm `duong_dan_tai_nguyen("giao_dien.ui")`.

**Bài tập**

Bài 3. Hai ô `QDoubleSpinBox` nối tín hiệu `valueChanged` vào hai hàm xử lý đổi đơn vị. Để tránh vòng lặp (ô C sửa ô F, ô F lại sửa ô C...), tạm khoá tín hiệu của ô bị sửa bằng `blockSignals`:

```python
    def c_sang_f(self, do_c: float) -> None:
        self.o_f.blockSignals(True)  # không để ô F gọi ngược lại
        self.o_f.setValue(do_c * 9 / 5 + 32)
        self.o_f.blockSignals(False)

    def f_sang_c(self, do_f: float) -> None:
        self.o_c.blockSignals(True)
        self.o_c.setValue((do_f - 32) * 5 / 9)
        self.o_c.blockSignals(False)
```

Bài 5. Qt gọi phương thức `closeEvent` của cửa sổ ngay trước khi đóng; ghi đè nó để lưu dữ liệu. Phần nạp lại được gọi ở cuối `__init__`:

```python
    def cac_viec(self) -> list[str]:
        so_muc = self.danh_sach.count()
        return [self.danh_sach.item(i).text() for i in range(so_muc)]

    def nap(self) -> None:
        if self.tep_luu.exists():
            noi_dung = self.tep_luu.read_text(encoding="utf-8")
            self.danh_sach.addItems(json.loads(noi_dung))

    def closeEvent(self, su_kien) -> None:  # tên do Qt quy định
        noi_dung = json.dumps(self.cac_viec(), ensure_ascii=False)
        self.tep_luu.write_text(noi_dung, encoding="utf-8")
        su_kien.accept()
```

Trong đó `self.tep_luu` là `Path.home() / ".viec_can_lam.json"`.

Bài 8. Một bộ kiểm thử gọn cho `bmi_logic.py` (16 phép thử, đều qua):

```python
import pytest

from bmi_logic import phan_loai, tinh_bmi


def test_tinh_bmi():
    assert tinh_bmi(60, 1.65) == pytest.approx(22.04, abs=0.01)


@pytest.mark.parametrize(
    ("can_nang", "chieu_cao"), [(0, 1.7), (-5, 1.7), (60, 0), (60, -1.6)]
)
def test_so_lieu_khong_duong_thi_bao_loi(can_nang, chieu_cao):
    with pytest.raises(ValueError):
        tinh_bmi(can_nang, chieu_cao)


@pytest.mark.parametrize(
    ("bmi", "mong_doi"),
    [
        (18.4, "Thiếu cân"),
        (18.5, "Bình thường"),
        (24.9, "Bình thường"),
        (25, "Thừa cân"),
        (29.9, "Thừa cân"),
        (30, "Béo phì"),
    ],
)
def test_phan_loai_tai_cac_nguong(bmi, mong_doi):
    assert phan_loai(bmi) == mong_doi
```

Bài 9. Trình tự lệnh gợi ý: `git init`; tạo `.gitignore`; sau mỗi bước phát triển chạy `git add .` và `git commit -m "..."`; khi làm bài 5 chạy `git switch -c luu-tep`, commit trên nhánh đó, rồi `git switch main` (hoặc `master`) và `git merge luu-tep`.

Bài 11. Hàm bỏ dấu dựa trên việc tách mỗi chữ cái có dấu thành chữ cái gốc và các dấu (dạng chuẩn hoá NFD), rồi bỏ các ký tự thuộc nhóm dấu (`Mn`). Chữ "đ" không tách được nên phải thay riêng:

```python
import unicodedata


def bo_dau(chuoi: str) -> str:
    """Trả về chuỗi chữ thường đã bỏ dấu tiếng Việt: "Bình" -> "binh"."""
    chuoi = chuoi.lower().replace("đ", "d")
    tach = unicodedata.normalize("NFD", chuoi)  # tách chữ cái và dấu
    return "".join(c for c in tach if unicodedata.category(c) != "Mn")
```

Kiểm thử: `bo_dau("Đỗ Thị Hương") == "do thi huong"`, `bo_dau("NGUYỄN") == "nguyen"`. Trong kho dữ liệu, thêm cột `ho_ten_khong_dau` được điền bằng `bo_dau(sv.ho_ten)` khi thêm, sửa; phương thức `tim` so khớp `bo_dau(tu_khoa)` với cột này.
