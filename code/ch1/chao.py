import sys

print("Tên chương trình:", sys.argv[0])
print("Các tham số:", sys.argv[1:])

if len(sys.argv) > 1:
    ten = sys.argv[1]
else:
    ten = "bạn"
print(f"Xin chào, {ten}!")
