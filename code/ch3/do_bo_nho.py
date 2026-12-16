import sys

n = 1_000_000
ds = [i * i for i in range(n)]        # list comprehension
gen = (i * i for i in range(n))       # biểu thức sinh

print(f"Danh sách : {sys.getsizeof(ds):>10,} byte")
print(f"Generator : {sys.getsizeof(gen):>10,} byte")
print(sum(ds) == sum(gen))
print("Duyệt lại generator:", sum(gen))
