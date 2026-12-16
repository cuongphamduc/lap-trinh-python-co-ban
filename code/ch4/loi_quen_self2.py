class SinhVien:
    def __init__(self, ho_ten: str) -> None:
        self.ho_ten = ho_ten

    def chao(self) -> None:
        print(f"Xin chào, tôi là {ho_ten}")    # thiếu self.


sv = SinhVien("Nguyễn Văn An")
sv.chao()
