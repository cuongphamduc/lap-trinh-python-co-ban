# Lập trình Python cơ bản – mã nguồn và gợi ý đáp án

Kho này đi kèm giáo trình *Lập trình Python cơ bản* (Học viện Công nghệ Bưu chính Viễn thông).

## Nội dung

| Thư mục | Nội dung |
|---|---|
| `code/chN/` | Mã nguồn các ví dụ của chương N, tên tệp đúng như trong sách |
| `code/chN/dap_an_*.py`, `code/ch6/dap_an/` | Lời giải một số bài tập lập trình |
| `dap_an/chuong_N.md` | Gợi ý đáp án câu hỏi ôn tập và bài tập chọn lọc của chương N |

Tệp `*.txt` có tên bắt đầu bằng `repl` hoặc chứa `_repl_` là bản ghi các phiên làm việc tương tác (dấu nhắc `>>>`).

## Cách dùng

Cần Python 3.14 trở lên.

```bash
git clone https://github.com/cuongphamduc/lap-trinh-python-co-ban.git
cd lap-trinh-python-co-ban
python code/ch1/xin_chao.py
```

Các ví dụ của chương 5 và chương 6 cần thêm thư viện bên thứ ba. Với uv:

```bash
uv venv
uv pip install numpy pandas matplotlib scikit-learn requests PyQt6 pytest ruff pyinstaller
uv run python code/ch5/<ten_tep>.py
```

Nhiều ví dụ đọc, ghi tệp trong thư mục hiện tại; nên chạy từ đúng thư mục của chương (`cd code/chN`).

## Tác giả

ThS. Phạm Đức Cường – Học viện Công nghệ Bưu chính Viễn thông (PTIT).

Góp ý về giáo trình và mã nguồn xin gửi về cuongpd@ptit.edu.vn hoặc mở một issue trên kho này.

## Lưu ý

Gợi ý đáp án chỉ là một trong nhiều cách làm đúng. Hãy tự làm trước khi đối chiếu.
