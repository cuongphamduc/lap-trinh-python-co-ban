class NhietDo:
    def __init__(self, do_c: float = 0.0) -> None:
        self.do_c = do_c               # đi qua setter để kiểm tra

    @property
    def do_c(self) -> float:
        return self._do_c

    @do_c.setter
    def do_c(self, gia_tri: float) -> None:
        if gia_tri < -273.15:
            raise ValueError("Nhiệt độ thấp hơn độ không tuyệt đối")
        self._do_c = gia_tri

    @property
    def do_f(self) -> float:
        return self._do_c * 9 / 5 + 32

    @do_f.setter
    def do_f(self, gia_tri: float) -> None:
        self.do_c = (gia_tri - 32) * 5 / 9


t = NhietDo(25)
print(t.do_c, t.do_f)
t.do_f = 212
print(t.do_c)
try:
    t.do_c = -300
except ValueError as loi:
    print("Lỗi:", loi)
