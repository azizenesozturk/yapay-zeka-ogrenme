import requests
import time
import csv

BASE_URL = "https://rota-app-alpha.vercel.app"

konumlar = [
    "Antalya", "İzmir", "Muğla", "Mersin", "Samsun", "Trabzon", "Ankara", "Konya",
    "Rize", "Zonguldak", "Artvin", "Bolu", "Kastamonu", "Giresun"
]

sonuclar = []

for konum in konumlar:
    print(f"'{konum}' için veri toplanıyor...")

    geo_res = requests.get(
        "https://nominatim.openstreetmap.org/search",
        params={"q": konum, "format": "json", "limit": 1, "accept-language": "tr"},
        headers={"User-Agent": "veri-toplama-scripti"}
    )
    geo_data = geo_res.json()

    if not geo_data:
        print(f"  '{konum}' bulunamadı, atlanıyor.")
        continue

    lat = float(geo_data[0]["lat"])
    lon = float(geo_data[0]["lon"])

    weather_res = requests.get(
        "https://api.open-meteo.com/v1/forecast",
        params={
            "latitude": lat,
            "longitude": lon,
            "daily": "temperature_2m_max,temperature_2m_min,precipitation_probability_max,windspeed_10m_max",
            "hourly": "temperature_2m,precipitation_probability,windspeed_10m",
            "timezone": "auto",
            "forecast_days": 5,
        }
    )
    weather_data = weather_res.json()

    marine_res = requests.get(
        "https://marine-api.open-meteo.com/v1/marine",
        params={
            "latitude": lat,
            "longitude": lon,
            "daily": "wave_height_max",
            "hourly": "wave_height",
            "timezone": "auto",
            "forecast_days": 5,
        }
    )
    marine_data = marine_res.json() if marine_res.ok else None

    daily = weather_data.get("daily", {})
    dates = daily.get("time", [])
    if not dates:
        continue

    start_date = dates[0]
    end_date = dates[-1]

    # Gemini'ye gerçekten sor (rota-app'in kendi API'sini kullanarak, kod değişikliği yok)
    print(f"  Gemini'den tavsiye isteniyor ({start_date} - {end_date})...")
    try:
        advice_res = requests.post(
            f"{BASE_URL}/api/advice",
            json={
                "location": konum,
                "startDate": start_date,
                "endDate": end_date,
                "activities": ["kamp"],
                "weatherData": {"weather": weather_data, "marine": marine_data},
            },
            timeout=60,
        )

        if not advice_res.ok:
            print(f"  Gemini isteği başarısız ({advice_res.status_code}), atlanıyor.")
            time.sleep(3)
            continue

        advice_data = advice_res.json()
        kamp_karari = advice_data.get("activities", {}).get("kamp", {})
        status = kamp_karari.get("status", "bilinmiyor")

    except requests.exceptions.RequestException as e:
        print(f"  Bağlantı hatası: {e}, bu konum atlanıyor.")
        time.sleep(3)
        continue

    for i, tarih in enumerate(dates):
        sonuclar.append({
            "konum": konum,
            "tarih": tarih,
            "sicaklik_max": daily["temperature_2m_max"][i],
            "sicaklik_min": daily["temperature_2m_min"][i],
            "yagis_yuzdesi": daily["precipitation_probability_max"][i],
            "ruzgar_hizi": daily["windspeed_10m_max"][i],
            "gemini_karari": status,
        })

    time.sleep(3)  # Gemini kotasını yormamak için biraz daha uzun bekle

if sonuclar:
    with open("gercek_veri_gemini_v2.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=sonuclar[0].keys())
        writer.writeheader()
        writer.writerows(sonuclar)
    print(f"\nToplam {len(sonuclar)} satır kaydedildi: gercek_veri_gemini_v2.csv")
else:
    print("\nHiç veri toplanamadı.")