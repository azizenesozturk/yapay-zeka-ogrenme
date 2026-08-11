from datetime import datetime

AYLAR = ['Ocak', 'Şubat', 'Mart', 'Nisan', 'Mayıs', 'Haziran', 'Temmuz',
         'Ağustos', 'Eylül', 'Ekim', 'Kasım', 'Aralık']


def tarihleri_grupla_ve_formatla(tarihler):
    """
    ['2026-08-12', '2026-08-13', '2026-08-14', '2026-08-16'] gibi bir listeyi
    '12-14 ve 16 Ağustos' gibi doğal bir metne çevirir.
    """
    gunler = sorted([datetime.strptime(t, '%Y-%m-%d') for t in tarihler])
    if not gunler:
        return ""

    ay_adi = AYLAR[gunler[0].month - 1]

    # Ardışık günleri aralık olarak grupla
    araliklar = []
    baslangic = gunler[0]
    onceki = gunler[0]

    for gun in gunler[1:]:
        if (gun - onceki).days == 1:
            onceki = gun
        else:
            araliklar.append((baslangic, onceki))
            baslangic = gun
            onceki = gun
    araliklar.append((baslangic, onceki))

    parcalar = []
    for baslangic, bitis in araliklar:
        if baslangic == bitis:
            parcalar.append(str(baslangic.day))
        else:
            parcalar.append(f"{baslangic.day}-{bitis.day}")

    if len(parcalar) == 1:
        tarih_metni = parcalar[0]
    else:
        tarih_metni = ", ".join(parcalar[:-1]) + f" ve {parcalar[-1]}"

    return f"{tarih_metni} {ay_adi}"


def cok_gunlu_yorum_uret(gunler, konum=None, aktivite="kamp"):
    """
    gunler: [{'tarih': '2026-08-12', 'karar': 'good', 'sicaklik_max': 27,
              'yagis_yuzdesi': 18, 'ruzgar_hizi': 12}, ...]
    Birden fazla günü karşılaştırmalı, akıcı bir paragrafa dönüştürür.
    """
    konum_ifadesi = f"{konum} genelinde " if konum else ""

    gruplar = {'good': [], 'warning': [], 'bad': []}
    for gun in gunler:
        gruplar[gun['karar']].append(gun)

    cumleler = []

    if gruplar['good']:
        tarihler = [g['tarih'] for g in gruplar['good']]
        tarih_metni = tarihleri_grupla_ve_formatla(tarihler)
        cumleler.append(
            f"{tarih_metni} tarihleri {konum_ifadesi}{aktivite} için en elverişli günler arasında."
        )

    if gruplar['warning']:
        tarihler = [g['tarih'] for g in gruplar['warning']]
        tarih_metni = tarihleri_grupla_ve_formatla(tarihler)
        ort_yagis = sum(g['yagis_yuzdesi'] for g in gruplar['warning']) / len(gruplar['warning'])
        ort_ruzgar = sum(g['ruzgar_hizi'] for g in gruplar['warning']) / len(gruplar['warning'])

        baglac = "Buna karşın" if cumleler else f"{tarih_metni} tarihlerinde"
        if cumleler:
            cumleler.append(
                f"{baglac}, {tarih_metni} tarihlerinde yağış ihtimali %{ort_yagis:.0f} ve rüzgar {ort_ruzgar:.0f} km/sa seviyesinde, dikkat gerektiriyor."
            )
        else:
            cumleler.append(
                f"{tarih_metni} tarihlerinde yağış ihtimali %{ort_yagis:.0f} ve rüzgar {ort_ruzgar:.0f} km/sa seviyesinde, dikkat gerektiriyor."
            )

    if gruplar['bad']:
        tarihler = [g['tarih'] for g in gruplar['bad']]
        tarih_metni = tarihleri_grupla_ve_formatla(tarihler)
        ort_yagis = sum(g['yagis_yuzdesi'] for g in gruplar['bad']) / len(gruplar['bad'])

        baglac = "Ayrıca" if cumleler else ""
        cumleler.append(
            f"{baglac} {tarih_metni} tarihlerinde %{ort_yagis:.0f}'e varan yağış ihtimali nedeniyle {aktivite} planları ertelenmeli.".strip()
        )

    return " ".join(cumleler)


if __name__ == "__main__":
    # Trabzon örneğine benzer bir test senaryosu
    trabzon_gunleri = [
        {'tarih': '2026-08-12', 'karar': 'good', 'sicaklik_max': 27, 'yagis_yuzdesi': 18, 'ruzgar_hizi': 12},
        {'tarih': '2026-08-13', 'karar': 'warning', 'sicaklik_max': 27, 'yagis_yuzdesi': 43, 'ruzgar_hizi': 11},
        {'tarih': '2026-08-14', 'karar': 'warning', 'sicaklik_max': 26, 'yagis_yuzdesi': 21, 'ruzgar_hizi': 23},
        {'tarih': '2026-08-15', 'karar': 'bad', 'sicaklik_max': 24, 'yagis_yuzdesi': 70, 'ruzgar_hizi': 11},
        {'tarih': '2026-08-16', 'karar': 'good', 'sicaklik_max': 26, 'yagis_yuzdesi': 18, 'ruzgar_hizi': 10},
    ]

    print(cok_gunlu_yorum_uret(trabzon_gunleri, konum="Trabzon", aktivite="kamp"))