import pandas as pd
from sklearn.tree import DecisionTreeClassifier

# Aynı veriyle modeli tekrar eğitelim (script'ler arasında model paylaşmak için basit yöntem)
df = pd.read_csv('veri.csv')
X = df[['yagis_yuzdesi', 'ruzgar_hizi', 'dalga_yuksekligi', 'sicaklik']]
y = df['karar']

model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X, y)

# Kendi örneğini buraya gir:
yeni_ornek = pd.DataFrame([{
    'yagis_yuzdesi': 20,
    'ruzgar_hizi': 15,
    'dalga_yuksekligi': 0.4,
    'sicaklik': 26,
}])

tahmin = model.predict(yeni_ornek)
olasiliklar = model.predict_proba(yeni_ornek)

print(f"Tahmin: {tahmin[0]}")
print(f"\nOlasılıklar:")
for sinif, olasilik in zip(model.classes_, olasiliklar[0]):
    print(f"  {sinif}: {olasilik * 100:.1f}%")