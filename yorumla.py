import random

def kamp_yorumu_uret(karar, sicaklik_max, sicaklik_min, yagis, ruzgar, konum=None, tarih=None):
    """
    Karar ağacının verdiği karara ve ham verilere göre,
    konum ve tarihi de içeren, doğal görünümlü bir Türkçe yorum cümlesi üretir.
    """
    konum_ifadesi = f"{konum}'da " if konum else ""
    tarih_ifadesi = f"{tarih} tarihinde" if tarih else "bugün"

    if ruzgar > 20:
        ruzgar_notu = f"öğle saatlerinde etkili olan {ruzgar:.0f} km/sa rüzgar dışında"
    elif ruzgar > 10:
        ruzgar_notu = f"{ruzgar:.0f} km/sa hafif rüzgarla birlikte"
    else:
        ruzgar_notu = "sakin bir rüzgarla"

    if yagis > 30:
        yagis_notu = f"%{yagis:.0f} yağış ihtimaline karşı hazırlıklı olmakta fayda var"
    elif yagis > 0:
        yagis_notu = f"düşük yağış ihtimali (%{yagis:.0f}) dışında hava açık"
    else:
        yagis_notu = "yağış beklenmiyor"

    if karar == 'good':
        sablonlar = [
            f"{konum_ifadesi}{tarih_ifadesi} {yagis_notu}, sıcaklık {sicaklik_max:.0f} derece civarında seyredecek. {ruzgar_notu.capitalize()} kamp için ideal bir gün.",
            f"{konum_ifadesi}{tarih_ifadesi} hava koşulları elverişli — sıcaklık {sicaklik_min:.0f}-{sicaklik_max:.0f}°C arasında, {yagis_notu}.",
            f"{konum_ifadesi}{tarih_ifadesi} {yagis_notu} ve {ruzgar_notu} kamp için oldukça uygun bir gün.",
            f"{konum_ifadesi}{tarih_ifadesi} hava açık ve güneşli. Gündüz sıcaklıkları {sicaklik_max:.0f}°C'yi bulurken, gece sıcaklıkları {sicaklik_min:.0f}°C'ye düşerek kamp için ferah bir ortam sunuyor.",
            f"{konum_ifadesi}{tarih_ifadesi} zemin kuru, {yagis_notu} ve rüzgar {ruzgar:.0f} km/sa seviyesinde — kamp için mükemmel koşullar.",
        ]
    elif karar == 'warning':
        if sicaklik_max > 35:
            sablonlar = [
                f"{konum_ifadesi}{tarih_ifadesi} sıcaklık {sicaklik_max:.0f} dereceye kadar çıkıyor, öğle saatlerinde gölgede kalmaya dikkat edin.",
                f"{tarih_ifadesi} yüksek sıcaklık ({sicaklik_max:.0f}°C) bunaltıcı olabilir, bol su bulundurun ve serin saatleri tercih edin.",
                f"{konum_ifadesi}{tarih_ifadesi} gündüz sıcaklıkları {sicaklik_max:.0f} dereceye ulaşacak, aşırı sıcaklara karşı yedek su taşımanız önerilir.",
                f"{konum_ifadesi}{tarih_ifadesi} sıcaklık {sicaklik_max:.0f}°C'yi bulsa da yağış beklenmiyor; sabah erken saatler daha uygun olacaktır.",
            ]
        elif yagis > 30:
            sablonlar = [
                f"{konum_ifadesi}{tarih_ifadesi} yağış ihtimali %{yagis:.0f}, su geçirmez ekipman bulundurmanız önerilir.",
                f"{tarih_ifadesi} %{yagis:.0f} yağış ihtimali var, çadırınızı buna göre hazırlayın.",
                f"{konum_ifadesi}{tarih_ifadesi} %{yagis:.0f}'e varan yağış ihtimali nedeniyle kapalı mekan alternatifleri bulundurulmalı.",
                f"{konum_ifadesi}{tarih_ifadesi} beklenen yağış (%{yagis:.0f}) zemini kaygan hale getirebilir, dikkatli olun.",
            ]
        else:
            sablonlar = [
                f"{konum_ifadesi}{tarih_ifadesi} {yagis_notu}, ancak {ruzgar_notu} çadırınızı sağlam sabitlemeniz önerilir.",
                f"{tarih_ifadesi} hava genel olarak uygun ama {ruzgar:.0f} km/sa rüzgara karşı dikkatli olun.",
                f"{konum_ifadesi}{tarih_ifadesi} rüzgar hızının {ruzgar:.0f} km/sa seviyesine çıkması dikkat gerektiriyor.",
                f"{konum_ifadesi}{tarih_ifadesi} genel olarak elverişli, yalnızca {ruzgar:.0f} km/sa rüzgar hamlelerine karşı tedbirli olun.",
            ]
    else:  # bad
        sablonlar = [
            f"{konum_ifadesi}{tarih_ifadesi} yağış ihtimali %{yagis:.0f} ile yüksek, kampı ertelemenizi öneririz.",
            f"{tarih_ifadesi} koşullar (yağış %{yagis:.0f}, rüzgar {ruzgar:.0f} km/sa) kamp için risklidir.",
            f"{konum_ifadesi}{tarih_ifadesi} artan yağışlar (%{yagis:.0f}) ve {ruzgar:.0f} km/sa rüzgar dış mekan aktivitelerini zorlaştırıyor.",
            f"{konum_ifadesi}{tarih_ifadesi} hava koşulları elverişsiz — %{yagis:.0f} yağış ihtimali ve güçlü rüzgar bir arada.",
        ]

    return random.choice(sablonlar)


def zemin_durumu(yagis):
    """Yağış ihtimaline göre zemin durumunu Gemini'nin kullandığı terimlerle döndürür."""
    if yagis < 20:
        return "Kuru"
    elif yagis < 50:
        return "Nemli"
    else:
        return "Kaygan"


def dalga_seviyesi(dalga_metre):
    """Dalga yüksekliğine göre kategori döndürür (Gemini'nin kullandığı terimlerle)."""
    if dalga_metre < 0.3:
        return "Hafif"
    elif dalga_metre < 0.8:
        return "Orta"
    else:
        return "Çok"


if __name__ == "__main__":
    print(kamp_yorumu_uret('good', 33, 26, 0, 21, konum="Burnaz Plajı", tarih="11 Ağustos 2026"))
    print()
    print(kamp_yorumu_uret('warning', 38, 27, 0, 21, konum="İzmir", tarih="13 Ağustos 2026"))
    print()
    print(kamp_yorumu_uret('bad', 22, 15, 77, 12, konum="Artvin", tarih="15 Ağustos 2026"))
    print()
    print("Zemin durumu (yagis=65):", zemin_durumu(65))
    print("Dalga seviyesi (0.9m):", dalga_seviyesi(0.9))