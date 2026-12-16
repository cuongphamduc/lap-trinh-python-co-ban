from sinh_vien import SinhVien


def cong_diem_thuong(sv: SinhVien, thuong: float) -> None:
    """Cộng điểm thưởng vào mọi điểm của sinh viên (tối đa 10)."""
    sv.diem = [min(d + thuong, SinhVien.DIEM_TOI_DA) for d in sv.diem]


an = SinhVien("B24DCCN001", "Nguyễn Văn An", [8.0, 9.5])
cong_diem_thuong(an, 1.0)
print(an.diem)                     # đối tượng bên ngoài đã thay đổi
