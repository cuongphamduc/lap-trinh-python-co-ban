from sinh_vien import SinhVien

du_lieu = {"ma_sv": "B24DCCN003", "ho_ten": "Lê Hoàng Dũng",
           "diem": [7.0, 8.5, 6.0]}
dung = SinhVien.tu_dict(du_lieu)           # gọi phương thức lớp qua tên lớp

print(dung.ho_ten, dung.diem, dung.xep_loai())
print(dung.thanh_dict())
print(SinhVien.diem_hop_le(11))            # không cần đối tượng
print(dung.diem_hop_le(9.5))               # gọi qua đối tượng cũng được
