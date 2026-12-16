import sqlite3
sqlite3.sqlite_version
kn = sqlite3.connect("hoc_tap.db")
kn.execute("""
    CREATE TABLE sinh_vien (
        ma_sv  TEXT PRIMARY KEY,
        ho_ten TEXT NOT NULL,
        lop    TEXT NOT NULL,
        diem   REAL
    )
""")
# --- insert
kn.execute("""INSERT INTO sinh_vien (ma_sv, ho_ten, lop, diem)
              VALUES ('B24CN001', 'Nguyễn Minh An', 'CN01', 9.4)""")
them = "INSERT INTO sinh_vien VALUES (?, ?, ?, ?)"
moi = ("B24CN002", "Lê Thanh Bình", "CN02", 4.2)
con_tro = kn.execute(them, moi)
ds = [
    ("B24CN003", "Phạm Thuỳ Chi", "CN03", 3.6),
    ("B24CN004", "Hoàng Văn Dũng", "CN01", 7.2),
    ("B24CN005", "Nguyễn Tiến Đạt", "CN02", 6.2),
    ("B24CN006", "Vũ Hương Giang", "CN03", None),
]
con_tro = kn.executemany(them, ds)
con_tro.rowcount
kn.commit()
# --- select
con_tro = kn.execute("SELECT * FROM sinh_vien")
con_tro.fetchone()
for hang in con_tro.fetchall():
    print(hang)

lenh = """SELECT ho_ten, diem FROM sinh_vien
          WHERE diem >= 5 ORDER BY diem DESC"""
for ho_ten, diem in kn.execute(lenh):
    print(f"{ho_ten:<18}{diem:>5}")

lenh = "SELECT ho_ten FROM sinh_vien WHERE lop = ?"
kn.execute(lenh, ("CN01",)).fetchall()
lenh = "SELECT ho_ten FROM sinh_vien WHERE ho_ten LIKE ?"
kn.execute(lenh, ("Nguyễn%",)).fetchall()
kn.execute("SELECT ho_ten FROM sinh_vien WHERE diem IS NULL").fetchall()
# --- thongke
lenh = "SELECT COUNT(*), AVG(diem), MAX(diem) FROM sinh_vien"
kn.execute(lenh).fetchone()
lenh = """SELECT lop, COUNT(*), ROUND(AVG(diem), 2) FROM sinh_vien
          GROUP BY lop ORDER BY lop"""
kn.execute(lenh).fetchall()
# --- update
con_tro = kn.execute("UPDATE sinh_vien SET diem = ? WHERE ma_sv = ?",
                     (8.0, "B24CN006"))
con_tro.rowcount
con_tro = kn.execute("DELETE FROM sinh_vien WHERE ma_sv = ?",
                     ("B24CN003",))
con_tro.rowcount
kn.commit()
kn.execute("SELECT COUNT(*) FROM sinh_vien").fetchone()[0]
# --- loi
kn.execute(them, ("B24CN001", "Trần Văn Trùng", "CN01", 5.0))
kn.execute("SELECT * FROM sinh_vien WHERE lop = ?", "CN01")
kn.execute("SELECT * FROM sinhvien")
# --- with
with kn:
    con_tro = kn.execute(
        "UPDATE sinh_vien SET diem = diem + 0.5 WHERE lop = 'CN02'")
    con_tro = kn.execute(them, ("B24CN001", "Trùng Mã", "CN02", 1.0))

lenh = "SELECT ma_sv, diem FROM sinh_vien WHERE lop = 'CN02'"
kn.execute(lenh).fetchall()
# --- row
kn.row_factory = sqlite3.Row
lenh = "SELECT * FROM sinh_vien WHERE ma_sv = ?"
hang = kn.execute(lenh, ("B24CN004",)).fetchone()
hang["ho_ten"], hang["diem"]
hang.keys()
hang[0]
# --- injection
ten = "x' OR '1'='1"
lenh = f"SELECT ma_sv FROM sinh_vien WHERE ho_ten = '{ten}'"
print(lenh)
[h["ma_sv"] for h in kn.execute(lenh)]
lenh = "SELECT ma_sv FROM sinh_vien WHERE ho_ten = ?"
[h["ma_sv"] for h in kn.execute(lenh, (ten,))]
# --- dong
kn.close()
kn.execute("SELECT 1")
