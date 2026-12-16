from datetime import datetime
from zoneinfo import ZoneInfo
viet_nam = ZoneInfo("Asia/Ho_Chi_Minh")
hop_lop = datetime(2026, 11, 24, 20, 0, tzinfo=viet_nam)
print(hop_lop)
print(hop_lop.astimezone(ZoneInfo("Europe/London")))
print(hop_lop.astimezone(ZoneInfo("Asia/Tokyo")))
