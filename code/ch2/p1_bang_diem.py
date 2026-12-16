ho_ten = ["Nguyễn Văn An", "Trần Thị Bình", "Lê Văn Cường", "Phạm Thu Dung"]
diem = [7.5, 9.0, 3.5, 8.25]

print(f"{'STT':<5}{'Họ và tên':<18}{'Điểm':>6}  {'Kết quả'}")
print("-" * 40)
for i in range(len(ho_ten)):
    ket_qua = "Đạt" if diem[i] >= 4.0 else "Không đạt"
    print(f"{i + 1:<5}{ho_ten[i]:<18}{diem[i]:>6.2f}  {ket_qua}")
print("-" * 40)
