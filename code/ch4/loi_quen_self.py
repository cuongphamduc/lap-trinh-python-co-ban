class SinhVien:
    def __init__(self, ho_ten: str) -> None:
        self.ho_ten = ho_ten

    def chao():                    # quên tham số self
        print("Xin chào!")


sv = SinhVien("Nguyễn Văn An")
sv.chao()
