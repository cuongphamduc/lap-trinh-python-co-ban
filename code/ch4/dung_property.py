class SinhVien:
    def __init__(self, ma_sv: str, ho_ten: str) -> None:
        self._ma_sv = ma_sv
        self.ho_ten = ho_ten           # gán qua setter bên dưới
        self._diem: list[float] = []

    @property
    def ma_sv(self) -> str:            # chỉ đọc: không có setter
        return self._ma_sv

    @property
    def ho_ten(self) -> str:           # getter
        return self._ho_ten

    @ho_ten.setter
    def ho_ten(self, gia_tri: str) -> None:    # setter: kiểm tra, chuẩn hoá
        gia_tri = " ".join(gia_tri.split())    # bỏ khoảng trắng thừa
        if not gia_tri:
            raise ValueError("Họ tên không được để trống")
        self._ho_ten = gia_tri.title()

    @property
    def diem(self) -> tuple[float, ...]:
        return tuple(self._diem)       # bản sao bất biến

    @property
    def diem_tb(self) -> float:        # thuộc tính tính toán
        if not self._diem:
            return 0.0
        return sum(self._diem) / len(self._diem)

    def them_diem(self, diem: float) -> None:
        if not 0 <= diem <= 10:
            raise ValueError(f"Điểm không hợp lệ: {diem}")
        self._diem.append(diem)


sv = SinhVien("B24DCCN001", "  nguyễn   văn an ")
print(sv.ho_ten)                   # đã được chuẩn hoá bởi setter
sv.them_diem(8.0)
sv.them_diem(9.0)
print(sv.ma_sv, sv.diem, sv.diem_tb)       # đọc như thuộc tính thường

sv.ho_ten = "Nguyễn Văn Anh"       # gán: setter được gọi
print(sv.ho_ten)


def thu(mo_ta: str, hanh_dong) -> None:
    """Thực hiện hanh_dong() và in ra ngoại lệ nếu có."""
    try:
        hanh_dong()
    except (AttributeError, ValueError) as loi:
        print(f"{mo_ta}\n    -> {type(loi).__name__}: {loi}")


def gan_ten_rong() -> None:
    sv.ho_ten = "   "


def gan_ma_sv() -> None:
    sv.ma_sv = "B24DCCN999"


def gan_diem_tb() -> None:
    sv.diem_tb = 10


thu("Gán họ tên rỗng", gan_ten_rong)
thu("Đổi mã sinh viên", gan_ma_sv)
thu("Gán điểm trung bình", gan_diem_tb)
thu("Thêm điểm 15 vào sv.diem", lambda: sv.diem.append(15))
thu("Thêm điểm 15 qua them_diem", lambda: sv.them_diem(15))
print(sv.ho_ten, sv.diem, sv.diem_tb)      # dữ liệu vẫn nguyên vẹn
