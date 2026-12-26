# Gợi ý đáp án – Chương 3

**Câu hỏi ôn tập**

**Câu 2.** `==` so sánh giá trị của hai đối tượng, còn `is` kiểm tra hai tên có trỏ tới cùng một đối tượng trong bộ nhớ hay không. Với `a = [1, 2]` và `b = [1, 2]` thì `a == b` là `True` nhưng `a is b` là `False`, vì đó là hai danh sách riêng biệt có nội dung giống nhau.

**Câu 3.** Kết quả là `[1, 2, 3, 4] [1, 2, 3, 4] [1, 2, 3, 5]`. Phép gán `b = a` không tạo danh sách mới nên `a` và `b` là hai tên của cùng một danh sách; thêm 4 qua `b` thì `a` cũng thay đổi. `c = a[:]` là một bản sao (nông) được tạo trước khi thêm 4, nên `c` độc lập và chỉ có thêm 5.

**Câu 4.** `s[1:4]` là `'YTH'`; `s[-2:]` là `'ON'`; `s[::2]` là `'PTO'`; `s[::-1]` là `'NOHTYP'`; `s[4:1:-1]` là `'OHT'`.

**Câu 5.** Kết quả là `[[1, 0], [1, 0], [1, 0]]`. Toán tử `*` bên ngoài không sao chép danh sách con mà chỉ nhân bản tham chiếu, nên ba hàng thực chất là một danh sách duy nhất; sửa qua hàng nào cũng thấy ở cả ba. Cách tạo đúng: `[[0] * 2 for _ in range(3)]`.

**Câu 6.** Khoá của từ điển phải băm được, mà mã băm phải không đổi trong suốt thời gian tồn tại của đối tượng. Danh sách là kiểu khả biến nên Python không cho băm; bộ là kiểu bất biến nên băm được. Tuy nhiên bộ `(1, [2, 3])` có chứa một danh sách nên cũng không băm được và không làm khoá được.

**Câu 7.** Kết quả gồm ba dòng: `P ['T', 'I'] T`; rồi `5 h-đ-đ-v-h`; rồi `{2, 3, 4}`. Chuỗi `"PTIT"` được tách bộ từng ký tự, phần giữa gom thành danh sách. Câu được tách thành 5 từ có độ dài 3, 2, 3, 3, 4; tập hợp chỉ giữ các độ dài khác nhau.

**Câu 9.** Generator không lưu sẵn các phần tử mà tạo ra từng phần tử khi được yêu cầu nên tốn rất ít bộ nhớ; đổi lại nó không có `len`, không có chỉ số và chỉ duyệt được một lần. Đoạn mã in ra `14 0`: lần `sum` đầu tiên duyệt hết generator (0 + 1 + 4 + 9), lần thứ hai không còn phần tử nào.

Có thể kiểm tra lại các câu "đoạn mã in ra gì" bằng REPL:

```pycon
>>> s = "PYTHON"
>>> s[1:4], s[-2:], s[::2], s[::-1], s[4:1:-1]
('YTH', 'ON', 'PTO', 'NOHTYP', 'OHT')
>>> dau, *giua, cuoi = "PTIT"
>>> tu = "học đi đôi với hành".split()
>>> print(len(tu), "-".join(t[0] for t in tu), {len(t) for t in tu})
5 h-đ-đ-v-h {2, 3, 4}
>>> g = (x * x for x in range(4))
>>> print(sum(g), sum(g))
14 0
```

**Bài tập**

**Bài 2.** Dùng tính chất giữ thứ tự chèn của từ điển: `dict.fromkeys` tạo từ điển có khoá là các phần tử, khoá trùng tự bị loại.

```python
def khu_trung_lap(day: list[int]) -> list[int]:
    return list(dict.fromkeys(day))


dong = "5 3 5 8 3 1 8 5"       # thay bằng input() khi chạy thật
cac_so = [int(x) for x in dong.split()]
print(*khu_trung_lap(cac_so))
```

```text
5 3 8 1
```

**Bài 3.**

```python
import re

MAU_MA_SV = r"[BN]\d{2}[A-Z]{4}\d{3}"


def chuan_hoa_ma(ma: str) -> str:
    ma = ma.strip().upper()
    if re.fullmatch(MAU_MA_SV, ma) is None:
        raise ValueError(f"Mã sinh viên không hợp lệ: {ma!r}")
    return ma


for thu in [" b24dccn007 ", "B24DC007"]:
    try:
        print(chuan_hoa_ma(thu))
    except ValueError as loi:
        print("Lỗi:", loi)
```

```text
B24DCCN007
Lỗi: Mã sinh viên không hợp lệ: 'B24DC007'
```

**Bài 5.** Dùng `setdefault` để gom các khoá cũ có cùng giá trị vào một danh sách.

```python
def dao_tu_dien(d: dict) -> dict:
    ket_qua = {}
    for khoa, gia_tri in d.items():
        ket_qua.setdefault(gia_tri, []).append(khoa)
    return ket_qua


print(dao_tu_dien({"An": "CN01", "Bình": "CN02", "Cường": "CN01"}))
```

```text
{'CN01': ['An', 'Cường'], 'CN02': ['Bình']}
```

**Bài 7.** Chuẩn hoá câu (bỏ dấu tiếng Việt, đổi thành chữ thường, chỉ giữ chữ cái và chữ số) rồi so sánh với chính nó đảo ngược.

```python
import unicodedata


def la_doi_xung(cau: str) -> bool:
    cau = cau.lower().replace("đ", "d")
    tach = unicodedata.normalize("NFD", cau)
    ky_tu = [c for c in tach if c.isalnum()]
    return ky_tu == ky_tu[::-1]


for cau in ["A man, a plan, a canal: Panama", "Tôi đi học", "Ma đã đâm"]:
    print(f"{cau!r}: {la_doi_xung(cau)}")
```

```text
'A man, a plan, a canal: Panama': True
'Tôi đi học': False
'Ma đã đâm': True
```

Sau khi tách về dạng NFD, các dấu thanh và dấu mũ là những ký tự riêng không thuộc nhóm chữ cái hay chữ số, nên điều kiện `c.isalnum()` loại chúng cùng lúc với khoảng trắng và dấu câu.

**Bài 11.** Hai từ là đảo chữ của nhau khi và chỉ khi dãy chữ cái đã sắp xếp của chúng giống nhau; dùng dãy đó (dưới dạng bộ) làm khoá.

```python
def gom_dao_chu(cac_tu: list[str]) -> list[list[str]]:
    nhom = {}
    for tu in cac_tu:
        khoa = tuple(sorted(tu.lower()))
        nhom.setdefault(khoa, []).append(tu)
    return [ds for ds in nhom.values() if len(ds) > 1]


tu = ["listen", "silent", "python", "enlist", "night", "thing", "java"]
print(gom_dao_chu(tu))
```

```text
[['listen', 'silent', 'enlist'], ['night', 'thing']]
```
