# Tính điểm tổng kết học phần theo ba đầu điểm thành phần.
# Trọng số do đề cương học phần quy định: 10% - 30% - 60%.

diem_chuyen_can = 10.0
diem_giua_ky = 7.0
diem_cuoi_ky = 8.0

diem_tong_ket = (
    0.1 * diem_chuyen_can
    + 0.3 * diem_giua_ky
    + 0.6 * diem_cuoi_ky
)

# Bảng điểm chính thức chỉ ghi một chữ số thập phân
print(f"Điểm tổng kết: {diem_tong_ket:.1f}")    # kết quả: 7.9
