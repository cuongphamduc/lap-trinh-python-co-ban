def tinh_tb(ds_diem: list[float]) -> float:
    return sum(ds_diem) / len(ds_diem)       # lỗi phát sinh ở đây


def bao_cao_lop(ten_lop: str, ds_diem: list[float]) -> None:
    diem_tb = tinh_tb(ds_diem)               # không bắt, lỗi đi tiếp
    print(f"Lớp {ten_lop}: trung bình {diem_tb:.2f}")


try:
    bao_cao_lop("D25CQCN01", [8.0, 6.5, 9.0])
    bao_cao_lop("D25CQCN02", [])
    bao_cao_lop("D25CQCN03", [7.0, 7.5])
except ZeroDivisionError:
    print("Có lớp chưa có điểm, dừng lập báo cáo.")
