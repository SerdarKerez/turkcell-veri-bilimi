# Süper Lig Oyuncu Performans Analizi (Keşifsel Veri Analizi - EDA)

Bu proje, **Veri Bilimi dersi final ödevi** kapsamında **Makine Öğrenmesi kullanmadan**, yalnızca temel Python veri bilimi kütüphaneleriyle uçtan uca bir **Keşifsel Veri Analizi (EDA)** sürecini göstermek amacıyla hazırlanmıştır.

## Projenin Amacı

Süper Lig'de forma giyen oyuncuların temel istatistikleri (yaş, maç sayısı, alınan süre, gol, asist, kartlar ve piyasa değeri) incelenerek şu sorulara yanıt aranmıştır:

- Veri setindeki eksik, hatalı formatlı ve tekrarlayan kayıtlar nasıl temizlenir?
- Hangi mevkiler ve hangi yaş grupları en yüksek piyasa değerine sahiptir?
- Oyuncuların sahada kaldığı süre ile ürettiği skor katkısı (`Gol + Asist`) arasında nasıl bir ilişki vardır?
- İstatistiksel olarak **aykırı değer (outlier)** sayılan oyuncular veri hatası mıdır, yoksa ligin yıldız oyuncuları mıdır?

## Kullanılan Kütüphaneler

Projede kesinlikle makine öğrenmesi kütüphanesi (`scikit-learn` vb.) kullanılmamıştır. Yalnızca aşağıdaki temel kütüphaneler kullanılmıştır:

- **NumPy**: İstatistiksel özetler (ortalama, medyan, standart sapma, çeyreklikler, IQR) ve koşullu sütun üretimi (`np.where`).
- **Pandas**: Veri okuma, inceleme, temizleme, tip dönüşümü, gruplama ve özellik üretimi.
- **Seaborn**: Dağılım, karşılaştırma, ilişki ve korelasyon grafikleri.
- **Matplotlib**: Grafik başlıkları, eksen etiketleri ve görsel düzenlemeler.

## Klasör Yapısı

```text
super-lig-eda-oyuncu-performansi/
├── data/
│   └── super_lig_oyuncular.csv   # Sentetik (kasıtlı kirletilmiş) Süper Lig veri seti
├── veri_olustur.py               # Veri setini tekrar üretilebilir şekilde oluşturan script
├── super_lig_eda.ipynb           # Uçtan uca EDA çalışmasının bulunduğu Jupyter Notebook
└── README.md                     # Proje açıklaması ve kullanım rehberi
```

## Veri Seti Hakkında

`data/super_lig_oyuncular.csv` dosyası `veri_olustur.py` tarafından sentetik olarak üretilmiştir. Gerçek dünya veri temizleme pratiği kazandırmak amacıyla veri setine kasıtlı olarak:

- Eksik değerler (`NaN`),
- Hatalı tip/format kayıtları (`"8.5M"`, `"4,2"`, `"€6.1"`, `"1850 dk"`, `"24 yaş"`),
- Metin tutarsızlıkları (büyük/küçük harf ve baş/son boşluklar),
- Yinelenen satırlar ve oyuncu adı eksik bozuk kayıtlar,
- İmkansız bir yaş girişi (`99`) ve gerçek yıldız oyunculardan kaynaklanan yüksek piyasa değeri/gol değerleri

eklenmiştir.

### Sütunlar

| Sütun | Açıklama |
| --- | --- |
| `Oyuncu` | Oyuncunun adı ve soyadı |
| `Takim` | Oynadığı Süper Lig kulübü |
| `Mevki` | Saha pozisyonu (`Kaleci`, `Defans`, `Orta Saha`, `Forvet`) |
| `Yas` | Oyuncunun yaşı |
| `Mac_Sayisi` | Sezon içinde oynadığı maç sayısı |
| `Dakika` | Toplam sahada kaldığı süre (dakika) |
| `Gol` | Attığı gol sayısı |
| `Asist` | Yaptığı asist sayısı |
| `Sari_Kart` | Gördüğü sarı kart sayısı |
| `Kirmizi_Kart` | Gördüğü kırmızı kart sayısı |
| `Piyasa_Degeri_MilyonEUR` | Tahmini piyasa değeri (Milyon €) |

> **Not:** İsterseniz Kaggle'dan indireceğiniz gerçek bir Süper Lig veri setini de yukarıdaki sütun adlarına uygun şekilde `data/super_lig_oyuncular.csv` konumuna koyarak notebook'u çalıştırabilirsiniz.

## Nasıl Çalıştırılır?

1. **Gerekli kütüphaneleri kurun:**

   ```bash
   python -m venv .venv
   # Windows PowerShell:
   .\.venv\Scripts\Activate.ps1
   pip install numpy pandas seaborn matplotlib jupyter
   ```

2. **(İsteğe bağlı) Veri setini yeniden üretin:**

   ```bash
   python veri_olustur.py
   ```

3. **Jupyter Notebook'u açıp tüm hücreleri çalıştırın:**

   ```bash
   jupyter notebook super_lig_eda.ipynb
   ```

   VS Code kullanıyorsanız `super_lig_eda.ipynb` dosyasını doğrudan açıp üstteki `.venv` Python çekirdeğini seçerek **"Run All"** butonuna tıklamanız yeterlidir.
