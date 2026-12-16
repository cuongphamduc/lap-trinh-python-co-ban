diem = [8.5, 7.0, 9.0, 6.5, 4.0]

for thu_tu, d in enumerate(diem, start=1):
    ket_qua = "đạt" if d >= 5 else "chưa đạt"
    print(f"Bài {thu_tu}: {d:>4} - {ket_qua}")

diem_tb = sum(diem) / len(diem)
print(f"Cao nhất: {max(diem)}, thấp nhất: {min(diem)}")
print(f"Điểm trung bình: {diem_tb:.2f}")
