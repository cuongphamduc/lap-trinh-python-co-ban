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
