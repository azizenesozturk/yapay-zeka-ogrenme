# Yapay Zeka Öğrenme Projesi

Makine öğrenmesinin temellerini uygulamalı olarak öğrenmek için hazırlanmış bir proje. Amaç, hava durumu verilerine göre "git / dikkatli git / gitme" kararı veren basit bir sınıflandırma modeli kurmak — [rota-app](https://github.com/azizenesozturk/rota-app) projesindeki yapay zeka destekli tavsiye motorunun küçük ölçekli, eğitici bir versiyonu.

## Amaç

Büyük bir dil modeli (LLM) kullanmak yerine, klasik bir makine öğrenmesi modelinin nasıl çalıştığını sıfırdan görmek: veri üretme, model eğitme, test etme ve yorumlama.

## Neler Yapıldı

1. **Sentetik veri üretimi** (`veri_uret.py`) — yağış, rüzgar, dalga ve sıcaklık değerlerine göre kural tabanlı "karar" etiketleri üretildi
2. **Dengesiz veri problemi** ile karşılaşıldı ve çözüldü — ilk veri setinde "git" kararı çok az örneklendiği için model bu sınıfı hiç öğrenemedi (%0 başarı), veri seti her sınıftan eşit sayıda (200'er) örnek içerecek şekilde yeniden dengelendi
3. **Karar Ağacı modeli eğitildi** (`model_egit.py`) — scikit-learn ile, dengeli veride %99.2 doğruluk elde edildi
4. **Özellik önemi analizi** — modelin hangi veriye (yağış, rüzgar, dalga, sıcaklık) ne kadar önem verdiği ölçüldü; sıcaklığın kararla hiç ilgisi olmadığı model tarafından doğru şekilde tespit edildi
5. **Model görselleştirildi** (`karar_agaci.png`) — kararın adım adım nasıl verildiği şeffaf şekilde gösterildi
6. **Yeni tahminler yapıldı** (`tahmin_yap.py`) — eğitilen model, hiç görmediği yeni senaryolarla test edildi

## Öğrenilen Temel Kavramlar

- Eğitim/test verisi ayrımı (train/test split)
- Dengesiz veri setinin doğruluk oranını nasıl yanıltabileceği
- Precision, recall, f1-score gibi değerlendirme metrikleri
- Karar ağacı mimarisi ve yorumlanabilirliği
- Özellik önemi (feature importance)

## Nasıl Çalıştırılır

```bash
# Sanal ortam oluştur ve aktif et
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)

# Kütüphaneleri kur
pip install scikit-learn pandas numpy matplotlib

# Veri seti oluştur
python veri_uret.py

# Modeli eğit ve değerlendir
python model_egit.py

# Yeni bir senaryo için tahmin al
python tahmin_yap.py
```

## Kullanılan Teknolojiler

- Python
- scikit-learn (Karar Ağacı sınıflandırıcı)
- pandas / numpy (veri işleme)
- matplotlib (görselleştirme)

## Sıradaki Adımlar

- [ ] Gerçek `rota-app` verisiyle (Open-Meteo + Gemini kararları) yeniden eğitmek
- [ ] Random Forest gibi daha gelişmiş bir model denemek
- [ ] Basit bir sinir ağı (neural network) ile karşılaştırmak
- [ ] Modeli rota-app projesine entegre etmek

## İlişkili Proje

Bu, [rota-app](https://github.com/azizenesozturk/rota-app) — hava durumu ve yapay zeka destekli seyahat/kamp tavsiye uygulaması — projesinin yan/öğrenme projesidir.

## Geliştirici

**Aziz Enes Öztürk**
- GitHub: [@azizenesozturk](https://github.com/azizenesozturk)
- E-posta: ozturkazizenes@gmail.com