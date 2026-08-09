import pandas as pd
import numpy as np

np.random.seed(42)

def karar_ver(yagis, ruzgar, dalga):
    if yagis > 60 or dalga > 1.2 or ruzgar > 35:
        return 'gitme'
    elif yagis > 30 or dalga > 0.6 or ruzgar > 20:
        return 'dikkatli'
    else:
        return 'git'

# Her kategoriden dengeli sayıda örnek üretene kadar rastgele deneyelim
rows = []
hedef_sayi = 200  # her kategoriden 200 tane istiyoruz
sayaclar = {'git': 0, 'dikkatli': 0, 'gitme': 0}

while min(sayaclar.values()) < hedef_sayi:
    yagis = np.random.uniform(0, 100)
    ruzgar = np.random.uniform(0, 50)
    dalga = np.random.uniform(0, 2.5)
    sicaklik = np.random.uniform(10, 40)
    karar = karar_ver(yagis, ruzgar, dalga)

    if sayaclar[karar] < hedef_sayi:
        rows.append({
            'yagis_yuzdesi': yagis,
            'ruzgar_hizi': ruzgar,
            'dalga_yuksekligi': dalga,
            'sicaklik': sicaklik,
            'karar': karar,
        })
        sayaclar[karar] += 1

df = pd.DataFrame(rows)
df = df.sample(frac=1, random_state=42).reset_index(drop=True)  # karıştır

df.to_csv('veri.csv', index=False)
print("Dengeli veri seti oluşturuldu: veri.csv")
print("\nKarar dağılımı:")
print(df['karar'].value_counts())