"""Lấy dự báo thời tiết 7 ngày từ API Open-Meteo và lưu ra tệp JSON."""
import json
from datetime import date
from pathlib import Path

import requests

URL = "https://api.open-meteo.com/v1/forecast"
TEP_LUU = Path("du_bao_ha_noi.json")


def lay_du_bao(vi_do: float, kinh_do: float, so_ngay: int = 7) -> dict:
    """Gọi API và trả về từ điển dữ liệu dự báo theo ngày.

    Ném RuntimeError kèm lời giải thích nếu không lấy được dữ liệu.
    """
    tham_so = {
        "latitude": vi_do,
        "longitude": kinh_do,
        "daily": "temperature_2m_max,temperature_2m_min,precipitation_sum",
        "timezone": "Asia/Bangkok",
        "forecast_days": so_ngay,
    }
    try:
        phan_hoi = requests.get(URL, params=tham_so, timeout=10)
        phan_hoi.raise_for_status()     # mã 4xx, 5xx -> ném HTTPError
    except requests.exceptions.Timeout:
        raise RuntimeError("Máy chủ phản hồi quá chậm, hãy thử lại sau.")
    except requests.exceptions.ConnectionError:
        raise RuntimeError("Không kết nối được, hãy kiểm tra mạng.")
    except requests.exceptions.HTTPError as loi:
        raise RuntimeError(f"Máy chủ báo lỗi: {loi}")
    return phan_hoi.json()["daily"]


def in_du_bao(theo_ngay: dict) -> None:
    """In bảng dự báo: mỗi ngày một dòng."""
    print(f"{'Ngày':<12}{'Thấp nhất':>10}{'Cao nhất':>10}{'Mưa (mm)':>10}")
    for ngay, thap, cao, mua in zip(
            theo_ngay["time"], theo_ngay["temperature_2m_min"],
            theo_ngay["temperature_2m_max"],
            theo_ngay["precipitation_sum"]):
        ngay_vn = date.fromisoformat(ngay).strftime("%d/%m/%Y")
        print(f"{ngay_vn:<12}{thap:>10.1f}{cao:>10.1f}{mua:>10.1f}")


if __name__ == "__main__":
    try:
        du_bao = lay_du_bao(21.03, 105.85)      # toạ độ Hà Nội
    except RuntimeError as loi:
        print("Lỗi:", loi)
    else:
        in_du_bao(du_bao)
        TEP_LUU.write_text(
            json.dumps(du_bao, ensure_ascii=False, indent=2),
            encoding="utf-8")
        print(f"Đã lưu dữ liệu vào {TEP_LUU}")
