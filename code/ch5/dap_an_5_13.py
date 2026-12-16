from kho_sinh_vien import KhoSinhVien, SinhVien


class KhoMoRong(KhoSinhVien):
    def top(self, n: int) -> list[SinhVien]:
        con_tro = self._kn.execute(
            """SELECT * FROM sinh_vien WHERE diem IS NOT NULL
               ORDER BY diem DESC LIMIT ?""", (n,))
        return [SinhVien(**hang) for hang in con_tro]

    def chuyen_lop(self, ma_sv: str, lop_moi: str) -> bool:
        with self._kn:
            con_tro = self._kn.execute(
                "UPDATE sinh_vien SET lop = ? WHERE ma_sv = ?",
                (lop_moi, ma_sv))
        return con_tro.rowcount == 1


kho = KhoMoRong()                       # CSDL trong bộ nhớ
kho.them_nhieu([SinhVien("SV01", "An", "CN01", 9.4),
                SinhVien("SV02", "Bình", "CN02", 4.2),
                SinhVien("SV03", "Chi", "CN03"),
                SinhVien("SV04", "Dũng", "CN01", 7.2)])
print([sv.ho_ten for sv in kho.top(2)])
print(kho.chuyen_lop("SV02", "CN01"), kho.chuyen_lop("SV99", "CN01"))
print(kho.thong_ke_theo_lop())
