diem_tb = 8.2
diem_ren_luyen = 75

if diem_tb >= 8.0:
    if diem_ren_luyen >= 80:
        print("Đủ điều kiện xét học bổng loại Giỏi.")
    else:
        print("Điểm học tập đạt, nhưng điểm rèn luyện chưa đủ.")
else:
    print("Điểm học tập chưa đủ điều kiện xét học bổng.")
