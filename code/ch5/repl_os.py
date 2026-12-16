import os
thu_muc = os.getcwd()
os.path.basename(thu_muc)
sorted(os.listdir("tai_ve"))[:3]
os.path.join("tai_ve", "anh", "lop.jpg")
os.makedirs("tam/a/b", exist_ok=True)
os.path.isdir("tam/a/b")
os.rename("tam/a/b", "tam/a/c")
os.listdir("tam/a")
# --- environ
os.environ.get("HOME") is not None
os.environ.get("KHOA_API", "chưa đặt")
os.environ["KHOA_API"]
