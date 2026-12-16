from collections import Counter
xep_loai = ["Khá", "Giỏi", "Khá", "Trung bình", "Khá", "Giỏi", "Yếu"]
dem = Counter(xep_loai)
dem
dem.most_common(2)
dem["Xuất sắc"]
dem.update(["Giỏi", "Giỏi"])
dem["Giỏi"], dem.total()
