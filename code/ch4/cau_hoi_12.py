def in_hoa(ham):
    def boc(*args, **kwargs):
        return ham(*args, **kwargs).upper()
    return boc


@in_hoa
def chao(ten: str) -> str:
    return f"Xin chào {ten}"


print(chao("An"))
print(chao.__name__)
