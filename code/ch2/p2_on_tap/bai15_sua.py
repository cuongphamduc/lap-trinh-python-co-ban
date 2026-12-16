def doc_diem(ten_tep):
    ds = []
    with open(ten_tep, encoding="utf-8") as tep:
        for dong in tep:
            ds.append(float(dong))            # đổi chuỗi thành số
    return ds


def diem_cao_nhat(ds):
    cao_nhat = ds[0]
    for i in range(len(ds)):                  # duyệt đủ mọi phần tử
        if ds[i] > cao_nhat:                  # thêm dấu hai chấm
            cao_nhat = ds[i]
    return cao_nhat


assert diem_cao_nhat([8.5, 7.0, 9.5]) == 9.5
print(f"Điểm cao nhất: {diem_cao_nhat(doc_diem('diem.txt'))}")
