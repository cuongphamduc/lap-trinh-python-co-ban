def tao_ham_cong_diem(thuong: float):
    """Trả về một hàm cộng điểm thưởng (không vượt quá 10)."""

    def cong(diem: float) -> float:
        return min(diem + thuong, 10.0)    # dùng biến thuong của hàm ngoài

    return cong                            # trả về hàm, không gọi hàm


cong_nua_diem = tao_ham_cong_diem(0.5)
cong_mot_diem = tao_ham_cong_diem(1.0)
print(cong_nua_diem(8.0), cong_mot_diem(8.0), cong_mot_diem(9.5))
