def doc_diem(ten_tep):
    ds = []
    with open(ten_tep) as tep:
        for dong in tep:
            ds.append(dong)
    return ds


def diem_cao_nhat(ds):
    cao_nhat = 0
    for i in range(len(ds) - 1):
        if ds[i] > cao_nhat
            cao_nhat = ds[i]
    return cao_nhat


print("Điểm cao nhất: " + diem_cao_nhat(doc_diem("diem.txt")))
