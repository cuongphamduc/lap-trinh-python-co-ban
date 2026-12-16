import requests
requests.__version__
URL = "https://api.open-meteo.com/v1/forecast"
tham_so = {
    "latitude": 21.03,              # vĩ độ của Hà Nội
    "longitude": 105.85,            # kinh độ của Hà Nội
    "current": "temperature_2m,relative_humidity_2m",
    "timezone": "Asia/Bangkok",     # múi giờ UTC+7
}
phan_hoi = requests.get(URL, params=tham_so, timeout=10)
phan_hoi.status_code
phan_hoi.ok
print(phan_hoi.url)
phan_hoi.headers["Content-Type"]
phan_hoi.text[:60]
# --- json
du_lieu = phan_hoi.json()
type(du_lieu)
list(du_lieu)[-3:]
du_lieu["current"]
du_lieu["current_units"]["temperature_2m"]
ht = du_lieu["current"]
print(f"Hà Nội lúc {ht['time']}: {ht['temperature_2m']} °C, "
      f"độ ẩm {ht['relative_humidity_2m']} %")
# --- loi
sai = requests.get(URL, params={"latitude": 999, "longitude": 105.85},
                   timeout=10)
sai.status_code, sai.ok
sai.json()
sai.raise_for_status()
# --- mang
requests.get("https://khong-ton-tai.invalid/", timeout=5)
