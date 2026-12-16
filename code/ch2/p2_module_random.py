import random

random.seed(7)        # cố định "hạt giống" để lần chạy nào cũng như nhau

print(random.randint(1, 6))          # số nguyên ngẫu nhiên từ 1 đến 6
print(random.random())               # số thực trong khoảng [0, 1)

ds_sv = ["An", "Bình", "Cường", "Dung", "Giang"]
print(random.choice(ds_sv))          # chọn ngẫu nhiên một phần tử
print(random.sample(ds_sv, 2))       # chọn 2 phần tử khác nhau
random.shuffle(ds_sv)                # xáo trộn danh sách tại chỗ
print(ds_sv)
