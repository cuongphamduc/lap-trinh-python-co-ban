class SinhVien:
    def __init__(self, ma_sv: str, ho_ten: str,
                 lop: str = "Chưa xếp lớp",
                 diem: list[float] | None = None) -> None:
        self.ma_sv = ma_sv
        self.ho_ten = ho_ten
        self.lop = lop
        self.diem = [] if diem is None else list(diem)
        self.da_tot_nghiep = False     # không cần tham số tương ứng


an = SinhVien("B24DCCN001", "Nguyễn Văn An")
binh = SinhVien("B24DCCN002", "Trần Thị Bình", "D24CQCN01-B")
dung = SinhVien("B24DCCN003", "Lê Hoàng Dũng", diem=[7.0, 8.5])

for sv in (an, binh, dung):
    print(f"{sv.ho_ten:15} | {sv.lop:13} | {sv.diem}")
