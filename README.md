# Yapay Zeka Öğrenme Projesi

Makine öğrenmesinin temellerini uygulamalı olarak öğrenmek için hazırlanmış bir proje. Amaç, hava durumu verilerine göre "git / dikkatli git / gitme" kararı veren basit bir sınıflandırma modeli kurmak — [rota-app](https://github.com/azizenesozturk/rota-app) projesindeki yapay zeka destekli tavsiye motorunun küçük ölçekli, eğitici bir versiyonu.

## Amaç

Büyük bir dil modeli (LLM) kullanmak yerine, klasik bir makine öğrenmesi modelinin nasıl çalıştığını sıfırdan görmek: veri üretme, model eğitme, test etme ve yorumlama. Ayrıca, sentetik (uydurma) veri ile gerçek dünya verisinin/gerçek bir yapay zekanın kararlarının ne kadar farklı davranabildiğini karşılaştırmak.

## Aşama 1: Sentetik Veriyle Model

`veri_uret.py` ile kendi kurallarımızla (basit eşik değerleri) sahte bir veri seti ürettik, `model_egit.py` ile bir Karar Ağacı modeli eğittik.

- İlk denemede veri dengesizdi ("git" kararı çok az örneklendi), model bu sınıfı hiç öğrenemedi (%0 başarı)
- Veri seti her sınıftan eşit (200'er) örnek içerecek şekilde dengelendi
- Dengeli veriyle **%99.2 doğruluk** elde edildi
- Özellik önemi: yağış (%38), rüzgar (%31), dalga (%31), sıcaklık (%0 — çünkü kuralımızda hiç kullanılmamıştı)

## Aşama 2: Gerçek Veriyle Model (Asıl Değerli Kısım)

`gercek_veri_topla.py` ile [rota-app](https://rota-app-alpha.vercel.app)'ın kendi API'sine (kod değişikliği yapılmadan, dışarıdan normal bir kullanıcı gibi) istek atarak, 14 farklı Türkiye şehri için **gerçek Open-Meteo hava verisi** ve **gerçek Gemini AI kararları** toplandı (70 satır).

`gercek_model_egit.py` ile bu gerçek veriyle yeni bir model eğitildi.

### Sonuçlar ve Bulgular

- **%94.4 doğruluk** elde edildi
- **En çarpıcı bulgu:** Özellik önemi analizinde `yagis_yuzdesi` (yağış ihtimali) **%0** çıktı — sentetik veri modelinde en önemli faktör oyken, gerçek Gemini kararlarında neredeyse hiç etkisi yokmuş
- Bunun yerine `sicaklik_max` (%43) ve `sicaklik_min` (%34) en belirleyici faktörler oldu
- **Yorum:** Ağustos ayında Türkiye'de yağış zaten doğal olarak az olduğu için, Gemini kararlarında asıl riski **aşırı sıcaklık** (37-39°C gibi) olarak değerlendirmiş — bu, insan tarafından yazılan basit "if yağış > X" kurallarıyla asla yakalanamayacak, bağlama duyarlı bir önceliklendirme
- Test edilen 70 satırın hiçbirinde "bad" (gitme) kararı çıkmadı — Gemini'nin "kamp" aktivitesi için "gitme" eşiği, tek günlük yüksek yağış ihtimalinden (örn. Artvin'de %65) bile daha yüksekmiş

Bu, projenin en temel sorusuna (*"neden hazır bir yapay zeka modeli kullanmak, kendi basit kurallarımızı yazmaktan daha değerli?"*) somut, deneysel bir cevap verdi: **gerçek bir dil modeli, insanın önceden tahmin edemeyeceği önceliklendirmeler yapabiliyor.**

## Öğrenilen Temel Kavramlar

- Eğitim/test verisi ayrımı (train/test split) ve `stratify` ile dengeli bölünme
- Dengesiz veri setinin doğruluk oranını nasıl yanıltabileceği
- Precision, recall, f1-score gibi değerlendirme metrikleri
- Karar ağacı mimarisi ve yorumlanabilirliği
- Özellik önemi (feature importance) ile "modelin gerçekte neye baktığını" ölçme
- Sentetik veri ile gerçek dünya/gerçek AI verisinin davranış farkı
- Var olan bir web uygulamasının API'sine dışarıdan (kodunu değiştirmeden) istek atarak veri toplama

## Nasıl Çalıştırılır

```bash
# Sanal ortam oluştur ve aktif et
python -m venv venv
source venv/Scripts/activate   # Windows (Git Bash)

# Kütüphaneleri kur
pip install scikit-learn pandas numpy matplotlib requests

# --- Sentetik veri ile ---
python veri_uret.py
python model_egit.py

# --- Gerçek veri ile ---
python gercek_veri_topla.py     # rota-app'in API'sinden gerçek veri toplar
python gercek_model_egit.py     # gerçek veriyle model eğitir
```

## Dosyalar

| Dosya | Açıklama |
|---|---|
| `veri_uret.py` | Sentetik (kural tabanlı) veri üretir |
| `model_egit.py` | Sentetik veriyle Karar Ağacı eğitir |
| `tahmin_yap.py` | Eğitilmiş modele yeni senaryo sorar |
| `gercek_veri_topla.py` | rota-app'in API'sinden gerçek hava verisi ve Gemini kararlarını toplar |
| `gercek_model_egit.py` | Gerçek veriyle Karar Ağacı eğitir |
| `karar_agaci.png` / `gercek_karar_agaci.png` | Modellerin görselleştirilmiş karar süreçleri |

## Kullanılan Teknolojiler

- Python
- scikit-learn (Karar Ağacı sınıflandırıcı)
- pandas / numpy (veri işleme)
- matplotlib (görselleştirme)
- requests (API çağrıları)
- Open-Meteo API (gerçek hava/deniz verisi)
- Google Gemini API (rota-app üzerinden, gerçek AI kararları)

## Sıradaki Adımlar

- [ ] Farklı aktiviteler (yüzme, yürüyüş) için de veri toplayıp karşılaştırmak
- [ ] "bad" (gitme) kararı örneği yakalayabilmek için daha ekstrem hava koşulu olan tarih/bölgeler denemek
- [ ] Random Forest gibi daha gelişmiş bir model denemek
- [ ] Daha büyük bir veri setiyle (yüzlerce satır) sonuçların ne kadar değiştiğini görmek

## İlişkili Proje

Bu, [rota-app](https://github.com/azizenesozturk/rota-app) — hava durumu ve yapay zeka destekli seyahat/kamp tavsiye uygulaması — projesinin yan/öğrenme projesidir.

## Geliştirici

**Aziz Enes Öztürk**
- GitHub: [@azizenesozturk](https://github.com/azizenesozturk)
- E-posta: ozturkazizenes@gmail.com