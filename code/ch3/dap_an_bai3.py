def khu_trung_lap(day: list[int]) -> list[int]:
    return list(dict.fromkeys(day))


dong = "5 3 5 8 3 1 8 5"       # thay bằng input() khi chạy thật
cac_so = [int(x) for x in dong.split()]
print(*khu_trung_lap(cac_so))
