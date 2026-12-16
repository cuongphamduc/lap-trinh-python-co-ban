class DongVat:
    def __init__(self, ten: str) -> None:
        self.ten = ten

    def keu(self) -> str:
        return "..."

    def gioi_thieu(self) -> str:
        return f"{self.ten} kêu {self.keu()}"


class Cho(DongVat):
    def keu(self) -> str:
        return "gâu gâu"


class ChoCon(Cho):
    def gioi_thieu(self) -> str:
        return super().gioi_thieu() + " (rất nhỏ)"


for con_vat in (DongVat("Con vật"), Cho("Vàng"), ChoCon("Mực")):
    print(con_vat.gioi_thieu())
print(isinstance(ChoCon("Mực"), DongVat), issubclass(DongVat, Cho))
