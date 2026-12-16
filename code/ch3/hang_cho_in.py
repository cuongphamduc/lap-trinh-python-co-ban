from collections import deque

hang_cho = deque()
hang_cho.append(("An", "bao_cao.docx", 12))
hang_cho.append(("Bình", "bai_tap.pdf", 3))
hang_cho.append(("Cường", "slide.pptx", 20))

thoi_diem = 0
while hang_cho:
    nguoi_gui, tai_lieu, so_trang = hang_cho.popleft()
    thoi_diem += so_trang * 2          # mỗi trang in mất 2 giây
    print(f"[{thoi_diem:>3}s] In xong {tai_lieu} của {nguoi_gui}")
    if tai_lieu == "bao_cao.docx":     # có người gửi thêm khi đang in
        hang_cho.append(("Dung", "don_xin_phep.docx", 1))
        print(f"      (Dung vừa gửi; hàng chờ còn {len(hang_cho)})")
