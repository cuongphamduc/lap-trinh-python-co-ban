def thong_bao_diem(ho_ten, diem, thang_diem=10, so_le=1):
    diem = round(diem, so_le)
    print(f"{ho_ten}: {diem}/{thang_diem}")


thong_bao_diem("An", 7.96)                 # dùng cả hai giá trị mặc định
thong_bao_diem("Bình", 3.27, 4)            # thang_diem = 4
thong_bao_diem("Cường", 9.126, so_le=2)    # chỉ thay so_le
