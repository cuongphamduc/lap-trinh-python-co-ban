from datetime import date, datetime
gio_thi = datetime(2027, 1, 11, 7, 30)
gio_thi.strftime("%d/%m/%Y")
gio_thi.strftime("%H:%M ngày %d tháng %m năm %Y")
f"{gio_thi:%d/%m/%Y %H:%M}"
gio_thi.isoformat()
datetime.strptime("25/12/2026 14:05", "%d/%m/%Y %H:%M")
date.strptime("02/09/2026", "%d/%m/%Y")
date.fromisoformat("2026-09-02")
datetime.strptime("2026-12-25", "%d/%m/%Y")
