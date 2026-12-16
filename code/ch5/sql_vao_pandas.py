"""Đọc kết quả một câu truy vấn SQL thẳng vào DataFrame của pandas."""
import sqlite3

import pandas as pd

kn = sqlite3.connect("sinh_vien.db")
lenh = "SELECT * FROM sinh_vien WHERE diem >= ? ORDER BY diem DESC"
df = pd.read_sql_query(lenh, kn, params=(8.5,))
kn.close()

print(df)
print("Điểm trung bình của nhóm này:", df["diem"].mean().round(2))
