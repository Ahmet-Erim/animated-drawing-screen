# Animasyonlu Çizim Ekranı (Toplar)

Bu uygulama PyQt6 kullanılarak geliştirilmiş modern bir arayüzde animasyonlu top çizim ekranı sağlar.

## Özellikler
- Çizim alanına tıklayarak sınırsız sayıda top ekleyebilirsiniz.
- 3 farklı boyut: Küçük (15), Orta (30), Büyük (45) piksel yarıçap.
- 3 farklı renk: Kırmızı, Yeşil, Mavi.
- Start: Hareketi başlatır (duran toplara rastgele hız ve yön atar).
- Stop: Hareketi durdurur (toplar bulundukları konumda kalır).
- Reset: Bütün topları siler, hız faktörünü sıfırlar.
- Speed Up: Tüm topların hızını her basışta %20 artırır.
- Hareket sırasında da yeni top eklenebilir ve otomatik olarak harekete katılır.

## Kurulum
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python app.py
```

## Kullanım
1. Boyut ve renk seçin.
2. Çizim alanına sol tıklayarak top ekleyin.
3. Start ile hareketi başlatın.
4. Speed Up ile hızlandırın, Stop ile durdurun.
5. Reset ile ekranı temizleyin.

## Teknik Notlar
- Animasyon `QTimer` ile ~60 FPS hızında güncellenir.
- Kenara çarpan toplar sekme (bounce) etkisi ile yön değiştirir.
- Hızlandırma mevcut hız vektörlerini çarpar; çok aşırı hızlarda GPU/CPU yükü artabilir.

## Geliştirme Önerileri
- Top ekleme için ayrı bir "Add" butonu eklemek.
- Topları sürükleyerek konum değiştirme.
- Belirli bir topu sağ tık ile silme.
- FPS göstergesi ekleme.
- Renk ve boyut sayısını kullanıcıya genişletme.

## Lisans
Eğitim amaçlı örnek proje.
