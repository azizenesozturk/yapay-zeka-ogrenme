import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# Veriyi oku
df = pd.read_csv('veri.csv')

# Girdi (X) ve çıktı (y) ayır
X = df[['yagis_yuzdesi', 'ruzgar_hizi', 'dalga_yuksekligi', 'sicaklik']]
y = df['karar']

# Veriyi eğitim ve test olarak böl (%80 eğitim, %20 test)
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Karar Ağacı modeli oluştur ve eğit
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# Test verisiyle tahmin yap
y_pred = model.predict(X_test)

# Doğruluk oranını yazdır
accuracy = accuracy_score(y_test, y_pred)
print(f"Modelin doğruluk oranı: {accuracy * 100:.1f}%")
print("\nDetaylı rapor:")
print(classification_report(y_test, y_pred))

# Modelin hangi özelliğe ne kadar önem verdiğini göster
print("\nHangi veri ne kadar önemli:")
for name, importance in zip(X.columns, model.feature_importances_):
    print(f"  {name}: {importance:.2f}")

# Karar ağacını görselleştir ve kaydet
plt.figure(figsize=(20, 10))
plot_tree(model, feature_names=X.columns, class_names=model.classes_, filled=True, fontsize=8)
plt.savefig('karar_agaci.png', dpi=150, bbox_inches='tight')
print("\nKarar ağacı görseli kaydedildi: karar_agaci.png")