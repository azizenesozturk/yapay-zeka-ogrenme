import pandas as pd
from sklearn.tree import DecisionTreeClassifier
from yorumla import kamp_yorumu_uret

# Modeli eğit (gerçek veriyle)
df = pd.read_csv('gercek_veri_gemini_v2.csv')
X = df[['sicaklik_max', 'sicaklik_min', 'yagis_yuzdesi', 'ruzgar_hizi']]
y = df['gemini_karari']

model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X, y)


# Eğitim verisindeki gerçek min/max değerleri hesapla (modelin "bildiği" aralık)
VERI_ARALIGI = {
    'sicaklik_max': (df['sicaklik_max'].min(), df['sicaklik_max'].max()),
    'yagis_yuzdesi': (df['yagis_yuzdesi'].min(), df['yagis_yuzdesi'].max()),
    'ruzgar_hizi': (df['ruzgar_hizi'].min(), df['ruzgar_hizi'].max()),
}


def tavsiye_al(sicaklik_max, sicaklik_min, yagis, ruzgar, konum=None, tarih=None):
    """
    Ham hava verisi alır, kendi eğittiğimiz modelle karar verir,
    kendi yazdığımız şablonla yorum üretir. Gemini'ye HİÇ ihtiyaç yok.
    """
    girdi = pd.DataFrame([{
        'sicaklik_max': sicaklik_max,
        'sicaklik_min': sicaklik_min,
        'yagis_yuzdesi': yagis,
        'ruzgar_hizi': ruzgar,
    }])

    karar = model.predict(girdi)[0]
    olasiliklar = model.predict_proba(girdi)[0]
    guven = max(olasiliklar) * 100

    # Model, eğitim verisinin çok dışındaki bir senaryoyla mı karşılaştı, kontrol et
    disinda_mi = (
        yagis > VERI_ARALIGI['yagis_yuzdesi'][1] * 1.1
        or ruzgar > VERI_ARALIGI['ruzgar_hizi'][1] * 1.1
    )

    yorum = kamp_yorumu_uret(karar, sicaklik_max, sicaklik_min, yagis, ruzgar, konum, tarih)

    if disinda_mi:
        yorum += " (Uyarı: bu koşullar modelin eğitim verisinin çok dışında, tahmin güvenilir olmayabilir.)"

    return {
        'karar': karar,
        'guven_yuzdesi': round(guven, 1),
        'yorum': yorum,
        'guvenilir_mi': not disinda_mi,
    }


if __name__ == "__main__":
    print("=== KENDİ YAPAY ZEKAMIZ (Gemini kullanmadan) ===\n")

    senaryolar = [
        ("Serin ve kuru bir gün", 26, 16, 5, 12),
        ("Aşırı sıcak bir gün", 39, 27, 0, 18),
        ("Yağışlı bir gün", 22, 15, 55, 20),
        ("Fırtınalı bir gün", 20, 12, 80, 42),
    ]

    for isim, smax, smin, yagis, ruzgar in senaryolar:
        sonuc = tavsiye_al(smax, smin, yagis, ruzgar)
        print(f"[{isim}]")
        print(f"  Karar: {sonuc['karar']} (%{sonuc['guven_yuzdesi']} güven)")
        print(f"  Yorum: {sonuc['yorum']}\n")