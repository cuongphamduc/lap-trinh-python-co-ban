"""In một số thông tin mà module sys cung cấp."""
import sys

print("Tham số dòng lệnh:", sys.argv)
print("Phiên bản Python :", sys.version.split()[0])
print("Bộ số phiên bản  :", sys.version_info[:3])
print("Hệ điều hành     :", sys.platform)
print("Số đường dẫn tìm module:", len(sys.path))

if len(sys.argv) < 2:
    print("Cách dùng: python thong_tin_he_thong.py TEN", file=sys.stderr)
    sys.exit(1)                         # mã thoát khác 0 = có lỗi
print(f"Xin chào, {sys.argv[1]}!")
