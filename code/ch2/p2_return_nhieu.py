def thong_ke(ds_diem):
    thap_nhat = min(ds_diem)
    cao_nhat = max(ds_diem)
    trung_binh = sum(ds_diem) / len(ds_diem)
    return thap_nhat, cao_nhat, trung_binh


ket_qua = thong_ke([7.5, 9.0, 6.0, 8.5])
print(ket_qua)

thap, cao, tb = thong_ke([7.5, 9.0, 6.0, 8.5])
print(f"Thấp nhất: {thap}, cao nhất: {cao}, trung bình: {tb:.2f}")
