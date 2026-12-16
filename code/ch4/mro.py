class Nguoi:
    def vai_tro(self) -> str:
        return "người"


class SinhVien(Nguoi):
    def vai_tro(self) -> str:
        return "đi học"


class GiangVien(Nguoi):
    def vai_tro(self) -> str:
        return "đi dạy"

    def cham_bai(self) -> str:
        return "chấm bài"


class TroGiang(SinhVien, GiangVien):
    pass


tg = TroGiang()
print(tg.vai_tro())                # của SinhVien: lớp cha đứng trước
print(tg.cham_bai())               # của GiangVien
print([lop.__name__ for lop in TroGiang.__mro__])
