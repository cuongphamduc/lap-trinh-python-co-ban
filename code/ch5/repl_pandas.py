import pandas as pd
pd.__version__
s = pd.Series([7.5, 8.0, 6.5], index=["An", "Bình", "Chi"])
s
s["Bình"], s.mean()
s[s >= 7]
bang = pd.DataFrame({
    "ho_ten": ["An", "Bình", "Chi"],
    "lop": ["CN01", "CN02", "CN01"],
    "diem": [7.5, 8.0, 6.5],
})
bang
bang.shape
bang["diem"]
# --- doc
df = pd.read_csv("diem_sinh_vien.csv")
df.shape
df.head()
df.tail(3)
list(df.columns)
df.dtypes
df.info()
df.describe()
# --- chon
df["cuoi_ky"].head(3)
type(df["cuoi_ky"]), type(df[["ho_ten", "cuoi_ky"]])
df[["ho_ten", "cuoi_ky"]].head(3)
# --- hang
df.iloc[0]
df.iloc[2:5, [1, 6]]
df.loc[2:4, ["ho_ten", "cuoi_ky"]]
# --- lociloc
df.iloc[0, 1], df.loc[0, "ho_ten"]
sv = df.set_index("ma_sv")
sv.loc["B24CN010"]
sv.loc["B24CN010", "cuoi_ky"]
sv.loc[["B24CN001", "B24CN036"], "ho_ten":"gio_tu_hoc"]
# --- loicot
df["diem"]
# --- loc
gioi = df[df["cuoi_ky"] >= 9]
gioi[["ho_ten", "lop", "cuoi_ky"]]
df[(df["lop"] == "CN02") & (df["vang"] >= 3)]
ho_nguyen = df["ho_ten"].str.startswith("Nguyễn")
df[ho_nguyen][["ma_sv", "ho_ten"]]
df.query("gio_tu_hoc >= 18 and cuoi_ky < 9")[["ho_ten", "cuoi_ky"]]
len(df[df["lop"].isin(["CN01", "CN03"])])
# --- loiloc
df[df["lop"] == "CN02" and df["vang"] >= 3]
# --- thieu
df.isna().sum()
df[df.isna().any(axis=1)]
df["giua_ky"].mean()
tv = df["giua_ky"].median()
tv
df["giua_ky"] = df["giua_ky"].fillna(tv)
df.loc[[6, 19], ["ho_ten", "giua_ky"]]
du = df.dropna()
len(df), len(du)
# --- themcot
df["tong_ket"] = (0.4 * df["giua_ky"] + 0.6 * df["cuoi_ky"]).round(1)
def xep_loai(diem: float) -> str:
    if pd.isna(diem):
        return "Chưa có"
    if diem >= 9.0:
        return "Xuất sắc"
    if diem >= 8.0:
        return "Giỏi"
    if diem >= 7.0:
        return "Khá"
    if diem >= 5.0:
        return "Trung bình"
    if diem >= 4.0:
        return "Yếu"
    return "Kém"

df["xep_loai"] = df["tong_ket"].apply(xep_loai)
df[["ho_ten", "giua_ky", "cuoi_ky", "tong_ket", "xep_loai"]].head()
df["xep_loai"].value_counts()
# --- sapxep
top = df.sort_values("tong_ket", ascending=False)
top[["ho_ten", "lop", "tong_ket"]].head(5)
df.sort_values(["lop", "tong_ket"], ascending=[True, False])[
    ["lop", "ho_ten", "tong_ket"]].head(4)
df.nlargest(3, "gio_tu_hoc")[["ho_ten", "gio_tu_hoc", "tong_ket"]]
# --- groupby
df.groupby("lop")["tong_ket"].mean()
nhom = df.groupby("lop")["tong_ket"]
nhom.agg(["count", "mean", "min", "max"]).round(2)
df.groupby("lop").agg(
    si_so=("ma_sv", "count"),
    gio_tb=("gio_tu_hoc", "mean"),
    diem_tb=("tong_ket", "mean"),
).round(2)
# --- groupby2
df.groupby("vang")["cuoi_ky"].mean().round(2)
pd.crosstab(df["lop"], df["xep_loai"])
df[["gio_tu_hoc", "vang", "cuoi_ky"]].corr().round(2)
# --- ghi
df.to_csv("ket_qua_tong_ket.csv", index=False, encoding="utf-8-sig")
thong_ke = df.groupby("lop")["tong_ket"].mean().round(2)
thong_ke.to_json("diem_tb_theo_lop.json")
print(open("diem_tb_theo_lop.json").read())
