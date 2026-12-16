from dataclasses import dataclass, field


@dataclass
class SinhVien:
    ma_sv: str
    ho_ten: str
    lop: str = "Chưa xếp lớp"                      # có mặc định
    diem: list[float] = field(default_factory=list)    # list riêng

    def diem_tb(self) -> float:        # vẫn thêm được phương thức
        return sum(self.diem) / len(self.diem) if self.diem else 0.0


an = SinhVien("B24DCCN001", "Nguyễn Văn An")
an.diem.append(8.5)
binh = SinhVien("B24DCCN002", "Trần Thị Bình", "D24CQCN01-B", [6.5, 7.0])

print(an)                                  # __repr__ được sinh tự động
print(binh)
print(an == SinhVien("B24DCCN001", "Nguyễn Văn An", diem=[8.5]))
print(binh.diem_tb())
