# Gợi ý đáp án – Chương 1

**Câu hỏi ôn tập**

Câu 2. Terminal chạy chương trình `python`; ba tham số truyền cho nó là `chao.py`, `An` và `2026`. Bên trong `chao.py`, `sys.argv` là danh sách `['chao.py', 'An', '2026']` – phần tử đầu là tên tệp, các phần tử sau là tham số ở dạng chuỗi.

Câu 3. Thư mục hiện tại là thư mục mà terminal đang "đứng". Python tìm tệp theo đường dẫn tương đối tính từ thư mục hiện tại, nên nếu tệp `xin_chao.py` nằm ở thư mục khác thì lệnh báo không tìm thấy. Cách xử lý: dùng `pwd`, `ls` để kiểm tra rồi `cd` tới đúng thư mục, hoặc viết đường dẫn đầy đủ tới tệp.

Câu 4. Màn hình không hiện gì. Chỉ REPL mới tự in giá trị của biểu thức; khi chạy tệp, muốn hiển thị phải viết `print(2 + 3)`.

Câu 6. Lệnh `python` trỏ tới bản Python nằm trong thư mục môi trường ảo. Kiểm chứng bằng `python -c "import sys; print(sys.prefix)"`: kết quả là đường dẫn tới thư mục `.venv`.

Câu 7. `pyproject.toml` mô tả dự án và liệt kê các thư viện dự án cần; `uv.lock` ghi chính xác phiên bản của từng gói để mọi máy cài giống nhau; `.venv` là môi trường ảo đã cài các gói đó. Không đưa `.venv` lên kho mã nguồn vì luôn dựng lại được bằng `uv sync`.

Câu 8. Khi dự án cần những thư viện không phải Python mà pip và uv không cài được, ví dụ CUDA cho GPU, FFmpeg, GDAL; hoặc khi nhóm làm việc đã thống nhất dùng conda.

**Bài tập**

Bài 2. Phiên REPL:

```pycon
>>> 7 * 24 * 60 * 60
604800
>>> 2 ** 100
1267650600228229401496703205376
>>> 2026 // 7
289
>>> 2026 % 7
3
```

Bài 5. Một lời giải:

```python
import sys

ten = sys.argv[1]
truong = sys.argv[2]
print(f"Xin chào {ten}, sinh viên {truong}!")
```

```bash
$ python chao2.py An PTIT
Xin chào An, sinh viên PTIT!
```

Bài 8. uv nhận thấy thư mục `.venv` không còn, liền tạo lại môi trường và cài lại đúng các gói ghi trong `uv.lock` rồi mới chạy chương trình. Điều này minh hoạ cho hình 1.8: `.venv` chỉ là kết quả cài đặt, luôn dựng lại được từ `pyproject.toml` và `uv.lock`.
