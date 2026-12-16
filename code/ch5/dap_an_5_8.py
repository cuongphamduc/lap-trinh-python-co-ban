import pandas as pd

df = pd.read_csv("diem_sinh_vien.csv")

# (a) 5 sinh viên có điểm cuối kỳ cao nhất của lớp CN03
cn03 = df[df["lop"] == "CN03"]
print(cn03.nlargest(5, "cuoi_ky")[["ho_ten", "cuoi_ky"]])

# (b) tỉ lệ đạt của từng lớp (bỏ sinh viên vắng thi)
co_diem = df.dropna(subset=["cuoi_ky"]).copy()
co_diem["dat"] = co_diem["cuoi_ky"] >= 5
print(co_diem.groupby("lop")["dat"].mean().round(2))

# (c) 3 sinh viên tiến bộ nhiều nhất
df["tien_bo"] = df["cuoi_ky"] - df["giua_ky"]
print(df.nlargest(3, "tien_bo")[["ho_ten", "giua_ky", "cuoi_ky",
                                 "tien_bo"]])
