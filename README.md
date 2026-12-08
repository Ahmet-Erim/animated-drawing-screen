# 🎨 Animated Drawing Screen

![Python](https://img.shields.io/badge/Python-3.8%2B-3776AB?logo=python&logoColor=white)
![PyQt6](https://img.shields.io/badge/GUI-PyQt6-41CD52?logo=qt&logoColor=white)

**[English](#english) · [Türkçe](#türkçe)**

---

## English

An interactive PyQt6 desktop app where you place colourful balls on a canvas and watch them bounce around in real time. It was built to practise event handling, custom painting and timer-based animation in Qt.

### Features

- **Click to add** an unlimited number of balls on the canvas.
- **3 sizes** (small 15 px, medium 30 px, large 45 px radius) and **3 colours** (red, green, blue).
- **Start / Stop**: start gives every ball a random speed and direction; stop freezes them in place.
- **Speed Up**: increases the speed of all balls by 20% on each press.
- **Reset**: removes all balls and resets the speed factor.
- Balls added while the animation is running join the motion automatically.
- Smooth **~60 FPS** animation driven by `QTimer`, with bounce on the edges.

### Tech Stack

| Area | Technology |
|------|------------|
| Language | Python 3 |
| GUI | PyQt6 (`QWidget`, `QPainter`, `QTimer`) |

### Getting Started

```bash
cd animated-ball-drawing-screen
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

More details: [animated-ball-drawing-screen/README.md](animated-ball-drawing-screen/README.md) (Turkish).

---

## Türkçe

Tuval üzerine renkli toplar yerleştirip gerçek zamanlı olarak sekmelerini izleyebildiğin etkileşimli bir PyQt6 masaüstü uygulaması. Qt'de olay yönetimi, özel çizim ve zamanlayıcı tabanlı animasyon pratiği için geliştirildi.

### Özellikler

- **Tıklayarak ekleme**: Çizim alanına sınırsız sayıda top eklenebilir.
- **3 boyut** (küçük 15 px, orta 30 px, büyük 45 px yarıçap) ve **3 renk** (kırmızı, yeşil, mavi).
- **Start / Stop**: Start her topa rastgele hız ve yön verir; Stop topları bulundukları yerde durdurur.
- **Speed Up**: Her basışta tüm topların hızını %20 artırır.
- **Reset**: Tüm topları siler ve hız çarpanını sıfırlar.
- Animasyon sırasında eklenen toplar otomatik olarak harekete katılır.
- `QTimer` ile **~60 FPS** akıcı animasyon ve kenarlarda sekme.

### Kullanılan Teknolojiler

| Alan | Teknoloji |
|------|-----------|
| Dil | Python 3 |
| Arayüz | PyQt6 (`QWidget`, `QPainter`, `QTimer`) |

### Kurulum ve Çalıştırma

```bash
cd animated-ball-drawing-screen
python -m venv .venv
# Windows: .venv\Scripts\activate   ·   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Ayrıntılı açıklama: [animated-ball-drawing-screen/README.md](animated-ball-drawing-screen/README.md)
