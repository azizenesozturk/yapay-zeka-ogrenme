import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier, plot_tree
from sklearn.metrics import accuracy_score, classification_report
import matplotlib.pyplot as plt

# Gerçek veriyi oku
df = pd.read_csv('gercek_veri_gemini_v2.csv')

print(f"Toplam satır: {len(df)}")
print("\nKarar dağılımı:")
print(df['gemini_karari'].value_counts())

# Girdi (X) ve çıktı (y) ayır
X = df[['sicaklik_max', 'sicaklik_min', 'yagis_yuzdesi', 'ruzgar_hizi']]
y = df['gemini_karari']

# Eğitim/test ayır
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

# Model eğit
model = DecisionTreeClassifier(max_depth=4, random_state=42)
model.fit(X_train, y_train)

# Test et
y_pred = model.predict(X_test)
accuracy = accuracy_score(y_test, y_pred)

print(f"\nModelin doğruluk oranı: {accuracy * 100:.1f}%")
print("\nDetaylı rapor:")
print(classification_report(y_test, y_pred, zero_division=0))

print("\nHangi veri ne kadar önemli:")
for name, importance in zip(X.columns, model.feature_importances_):
    print(f"  {name}: {importance:.2f}")

# Görselleştir
plt.figure(figsize=(20, 10))
plot_tree(model, feature_names=X.columns, class_names=model.classes_, filled=True, fontsize=8)
plt.savefig('gercek_karar_agaci.png', dpi=150, bbox_inches='tight')
print("\nKarar ağacı görseli kaydedildi: gercek_karar_agaci.png")