"""
Süper Lig Oyuncu Performans Veri Seti Üretim Scripti
---------------------------------------------------
Bu script, Keşifsel Veri Analizi (EDA) çalışması için gerçekçi bir
sentetik Süper Lig oyuncu veri seti üretir ve 'data/super_lig_oyuncular.csv'
dosyasına kaydeder.

Veri setine kasıtlı olarak gerçek hayatta sık karşılaşılan şu veri
kirlilikleri eklenmiştir:
  1. Eksik değerler (NaN)
  2. Hatalı tip ve format kayıtları ('8.5M', '4,2', '1850 dk' vb.)
  3. Metin tutarsızlıkları (büyük/küçük harf, baş/son boşluk)
  4. Yinelenen (duplicate) satırlar
  5. İmkansız giriş hatası (ör. hatalı yaş) ve gerçek yıldız aykırı değerler
"""

import os
import numpy as np
import pandas as pd


def sentetik_veri_olustur(seed: int = 42) -> pd.DataFrame:
    """Sabit rastgelelik tohumu (seed) ile tekrar üretilebilir veri seti oluşturur."""
    rng = np.random.default_rng(seed)

    takimlar = [
        "Galatasaray",
        "Fenerbahçe",
        "Beşiktaş",
        "Trabzonspor",
        "Başakşehir",
        "Samsunspor",
        "Eyüpspor",
        "Göztepe",
        "Konyaspor",
        "Alanyaspor",
        "Antalyaspor",
        "Rizespor",
        "Kasımpaşa",
        "Gaziantep FK",
        "Kayserispor",
        "Sivasspor",
        "Bodrum FK",
        "Hatayspor",
    ]

    # Üst sıralardaki takımlarda ortalama piyasa değeri daha yüksek olacak
    takim_carpani = {
        "Galatasaray": 2.4,
        "Fenerbahçe": 2.3,
        "Beşiktaş": 1.8,
        "Trabzonspor": 1.45,
        "Başakşehir": 1.25,
        "Samsunspor": 1.05,
        "Eyüpspor": 1.0,
        "Göztepe": 0.95,
        "Konyaspor": 0.85,
        "Alanyaspor": 0.85,
        "Antalyaspor": 0.85,
        "Rizespor": 0.85,
        "Kasımpaşa": 0.9,
        "Gaziantep FK": 0.78,
        "Kayserispor": 0.75,
        "Sivasspor": 0.75,
        "Bodrum FK": 0.72,
        "Hatayspor": 0.70,
    }

    # Özgün Türk ve yabancı oyuncu isim havuzları
    turk_adlari = [
        "Emre", "Kerem", "Mert", "Barış", "Yunus", "Kaan", "Abdülkerim", "İrfan",
        "Orkun", "Semih", "Oğuz", "Berkan", "Eren", "Halil", "Umut", "Burak",
        "Serkan", "Arda", "Cengiz", "Hakan", "Taylan", "Yusuf", "Enes", "Gökhan",
        "Tolga", "Mertcan", "Alperen", "Doğan", "Batuhan", "Selim", "Furkan", "Ömer",
        "Tuğrul", "Safa", "Volkan", "Onur", "Efe", "Kubilay", "Rıdvan", "Caner",
    ]
    turk_soyadlari = [
        "Yılmaz", "Kaya", "Demir", "Çelik", "Şahin", "Yıldız", "Aydın", "Öztürk",
        "Arslan", "Doğan", "Kılıç", "Aslan", "Çetin", "Kara", "Koç", "Kurt",
        "Özdemir", "Şimşek", "Polat", "Korkmaz", "Özcan", "Erdoğan", "Aktaş", "Güneş",
        "Bozkurt", "Taş", "Sarı", "Karahan", "Bulut", "Tekin", "Avcı", "Uçar",
    ]
    yabanci_adlari = [
        "Lucas", "Mateo", "Victor", "Davinson", "Dusan", "Fred", "Rafael", "Edin",
        "Simon", "Gabriel", "Tomas", "Bruno", "Marco", "Luka", "Andre", "Samuel",
        "Daniel", "Carlos", "Nicolas", "Ivan", "Kevin", "Diego", "Stefan", "Mamadou",
        "Youssef", "Sofyan", "Moussa", "Pedro", "Enzo", "Filip", "Jonas", "Hugo",
    ]
    yabanci_soyadlari = [
        "Silva", "Morales", "Petrov", "Kowalski", "Diallo", "Costa", "Fernandes",
        "Novak", "Ribeiro", "Kovacic", "Santos", "Mendes", "Sosa", "Bianchi",
        "Traore", "Gomez", "Koulibaly", "Rossi", "Larsen", "Vargas", "Haddad",
        "Popovic", "Martins", "Navarro", "Serrano", "Bozic", "Diop", "Okafor",
    ]

    kullanilan_isimler = set()

    def benzersiz_isim_uret() -> str:
        while True:
            if rng.random() < 0.55:
                isim = f"{rng.choice(turk_adlari)} {rng.choice(turk_soyadlari)}"
            else:
                isim = f"{rng.choice(yabanci_adlari)} {rng.choice(yabanci_soyadlari)}"
            if isim not in kullanilan_isimler:
                kullanilan_isimler.add(isim)
                return isim

    # Her takımdan 14 oyuncu -> 18 * 14 = 252 benzersiz oyuncu
    mevki_plani = (
        ["Kaleci"] * 2
        + ["Defans"] * 4
        + ["Orta Saha"] * 5
        + ["Forvet"] * 3
    )

    kayitlar = []

    for takim in takimlar:
        carpan = takim_carpani[takim]
        for mevki in mevki_plani:
            oyuncu = benzersiz_isim_uret()

            # Yaş dağılımı (kaleciler ortalama biraz daha tecrübeli)
            if mevki == "Kaleci":
                yas = int(np.clip(np.round(rng.normal(28.5, 4.2)), 19, 38))
            else:
                yas = int(np.clip(np.round(rng.normal(26.2, 3.8)), 18, 36))

            # Maç sayısı ve süre
            if mevki == "Kaleci":
                mac_sayisi = int(rng.choice([rng.integers(24, 35), rng.integers(3, 14)], p=[0.6, 0.4]))
                ort_dk = rng.uniform(82, 90)
            else:
                mac_sayisi = int(np.clip(np.round(rng.normal(23, 7.5)), 4, 34))
                ort_dk = rng.uniform(42, 86)

            dakika = int(np.clip(np.round(mac_sayisi * ort_dk), mac_sayisi * 15, mac_sayisi * 90))
            oynanan_90 = dakika / 90.0

            # Mevkiye göre gol, asist ve kart istatistikleri
            if mevki == "Kaleci":
                gol = 0
                asist = int(rng.random() < 0.08)
                sari_kart = int(np.clip(rng.poisson(0.06 * oynanan_90), 0, 5))
                kirmizi_kart = int(rng.random() < 0.05)
                temel_deger = rng.uniform(0.6, 4.5)
            elif mevki == "Defans":
                gol = int(np.clip(rng.poisson(0.07 * oynanan_90), 0, 6))
                asist = int(np.clip(rng.poisson(0.07 * oynanan_90), 0, 6))
                sari_kart = int(np.clip(rng.poisson(0.24 * oynanan_90), 0, 12))
                kirmizi_kart = int(rng.random() < 0.14)
                temel_deger = rng.uniform(0.8, 6.2)
            elif mevki == "Orta Saha":
                gol = int(np.clip(rng.poisson(0.16 * oynanan_90), 0, 11))
                asist = int(np.clip(rng.poisson(0.21 * oynanan_90), 0, 13))
                sari_kart = int(np.clip(rng.poisson(0.21 * oynanan_90), 0, 11))
                kirmizi_kart = int(rng.random() < 0.10)
                temel_deger = rng.uniform(1.0, 8.5)
            else:  # Forvet
                gol = int(np.clip(rng.poisson(0.39 * oynanan_90), 0, 22))
                asist = int(np.clip(rng.poisson(0.16 * oynanan_90), 0, 10))
                sari_kart = int(np.clip(rng.poisson(0.14 * oynanan_90), 0, 8))
                kirmizi_kart = int(rng.random() < 0.07)
                temel_deger = rng.uniform(1.2, 9.5)

            # Yaş faktörü: 22-27 yaş bandında piyasa değeri zirve yapar, 31+ sonrası düşer
            if yas <= 21:
                yas_carpani = 1.05
            elif yas <= 27:
                yas_carpani = 1.25
            elif yas <= 30:
                yas_carpani = 0.90
            else:
                yas_carpani = 0.55

            # Skor katkısı ve oynanan süre piyasa değerine olumlu etki etsin
            performans_bonusu = 1.0 + (gol * 0.05) + (asist * 0.04) + (oynanan_90 * 0.01)
            gurultu = rng.uniform(0.75, 1.28)
            piyasa_degeri = round(float(np.clip(temel_deger * carpan * yas_carpani * performans_bonusu * gurultu, 0.25, 24.0)), 2)

            kayitlar.append(
                {
                    "Oyuncu": oyuncu,
                    "Takim": takim,
                    "Mevki": mevki,
                    "Yas": yas,
                    "Mac_Sayisi": mac_sayisi,
                    "Dakika": dakika,
                    "Gol": gol,
                    "Asist": asist,
                    "Sari_Kart": sari_kart,
                    "Kirmizi_Kart": kirmizi_kart,
                    "Piyasa_Degeri_MilyonEUR": piyasa_degeri,
                }
            )

    df = pd.DataFrame(kayitlar)

    # ------------------------------------------------------------------
    # Gerçek yıldız oyuncular (istatistiksel olarak anlamlı aykırı değerler)
    # ------------------------------------------------------------------
    yildiz_oyuncular = [
        {
            "Oyuncu": "Victor Osimhen",
            "Takim": "Galatasaray",
            "Mevki": "Forvet",
            "Yas": 26,
            "Mac_Sayisi": 30,
            "Dakika": 2580,
            "Gol": 28,
            "Asist": 6,
            "Sari_Kart": 4,
            "Kirmizi_Kart": 0,
            "Piyasa_Degeri_MilyonEUR": 70.0,
        },
        {
            "Oyuncu": "Gabriel Sara",
            "Takim": "Galatasaray",
            "Mevki": "Orta Saha",
            "Yas": 25,
            "Mac_Sayisi": 31,
            "Dakika": 2640,
            "Gol": 6,
            "Asist": 12,
            "Sari_Kart": 5,
            "Kirmizi_Kart": 0,
            "Piyasa_Degeri_MilyonEUR": 32.0,
        },
        {
            "Oyuncu": "Youssef En-Nesyri",
            "Takim": "Fenerbahçe",
            "Mevki": "Forvet",
            "Yas": 27,
            "Mac_Sayisi": 32,
            "Dakika": 2410,
            "Gol": 24,
            "Asist": 5,
            "Sari_Kart": 3,
            "Kirmizi_Kart": 0,
            "Piyasa_Degeri_MilyonEUR": 36.0,
        },
        {
            "Oyuncu": "Gedson Fernandes",
            "Takim": "Beşiktaş",
            "Mevki": "Orta Saha",
            "Yas": 26,
            "Mac_Sayisi": 31,
            "Dakika": 2710,
            "Gol": 7,
            "Asist": 9,
            "Sari_Kart": 8,
            "Kirmizi_Kart": 0,
            "Piyasa_Degeri_MilyonEUR": 27.5,
        },
    ]
    df = pd.concat([df, pd.DataFrame(yildiz_oyuncular)], ignore_index=True)

    # ------------------------------------------------------------------
    # Kasıtlı veri kirlilikleri (gerçek dünya senaryosu için)
    # ------------------------------------------------------------------
    # Sütunlarda metin formatı ekleyebilmek için object tipine dönüştürüyoruz
    df["Yas"] = df["Yas"].astype(object)
    df["Dakika"] = df["Dakika"].astype(object)
    df["Piyasa_Degeri_MilyonEUR"] = df["Piyasa_Degeri_MilyonEUR"].astype(object)

    # 1) Eksik değerler (NaN)
    eksik_yas_idx = [12, 47, 93, 138, 184, 229]
    eksik_deger_idx = [5, 34, 68, 112, 159, 197, 221, 244]
    eksik_asist_idx = [19, 88, 145, 206]
    eksik_gol_idx = [77, 173]
    eksik_dakika_idx = [28, 131, 215]

    for i in eksik_yas_idx:
        df.loc[i, "Yas"] = np.nan
    for i in eksik_deger_idx:
        df.loc[i, "Piyasa_Degeri_MilyonEUR"] = np.nan
    for i in eksik_asist_idx:
        df.loc[i, "Asist"] = np.nan
    for i in eksik_gol_idx:
        df.loc[i, "Gol"] = np.nan
    for i in eksik_dakika_idx:
        df.loc[i, "Dakika"] = np.nan

    # 2) Hatalı tip ve format kayıtları
    df.loc[15, "Piyasa_Degeri_MilyonEUR"] = f"{df.loc[15, 'Piyasa_Degeri_MilyonEUR']}M"
    df.loc[62, "Piyasa_Degeri_MilyonEUR"] = str(df.loc[62, "Piyasa_Degeri_MilyonEUR"]).replace(".", ",")
    df.loc[104, "Piyasa_Degeri_MilyonEUR"] = f"€{df.loc[104, 'Piyasa_Degeri_MilyonEUR']}"
    df.loc[149, "Piyasa_Degeri_MilyonEUR"] = f" {df.loc[149, 'Piyasa_Degeri_MilyonEUR']} M "
    df.loc[201, "Piyasa_Degeri_MilyonEUR"] = str(df.loc[201, "Piyasa_Degeri_MilyonEUR"]).replace(".", ",")

    df.loc[23, "Dakika"] = f"{df.loc[23, 'Dakika']} dk"
    df.loc[118, "Dakika"] = f" {df.loc[118, 'Dakika']} "
    df.loc[190, "Dakika"] = f"{int(df.loc[190, 'Dakika']):,}".replace(",", ".")

    df.loc[41, "Yas"] = f"{df.loc[41, 'Yas']} yaş"
    df.loc[165, "Yas"] = f" {df.loc[165, 'Yas']} "

    # 3) Metin tutarsızlıkları (büyük/küçük harf ve boşluk)
    df.loc[3, "Takim"] = " galatasaray "
    df.loc[17, "Takim"] = "FENERBAHÇE "
    df.loc[31, "Takim"] = " beşiktaş"
    df.loc[44, "Takim"] = "trabzonspor"
    df.loc[95, "Mevki"] = "forvet "
    df.loc[122, "Mevki"] = " ORTA SAHA"
    df.loc[154, "Mevki"] = "defans"
    df.loc[181, "Mevki"] = " kaleci "

    # 4) Açıkça hatalı / imkansız veri girişi (silinmesi veya düzeltilmesi gereken)
    df.loc[108, "Yas"] = 99  # İmkansız futbolcu yaşı -> medyan ile düzeltilecek

    # 5) Oyuncu adı tamamen eksik olan kullanışsız kayıtlar (silme gerekçesi için)
    bozuk_kayitlar = pd.DataFrame(
        [
            {
                "Oyuncu": np.nan,
                "Takim": "Konyaspor",
                "Mevki": "Orta Saha",
                "Yas": np.nan,
                "Mac_Sayisi": 0,
                "Dakika": np.nan,
                "Gol": np.nan,
                "Asist": np.nan,
                "Sari_Kart": 0,
                "Kirmizi_Kart": 0,
                "Piyasa_Degeri_MilyonEUR": np.nan,
            },
            {
                "Oyuncu": np.nan,
                "Takim": "Alanyaspor",
                "Mevki": "Defans",
                "Yas": 25,
                "Mac_Sayisi": 0,
                "Dakika": 0,
                "Gol": 0,
                "Asist": 0,
                "Sari_Kart": 0,
                "Kirmizi_Kart": 0,
                "Piyasa_Degeri_MilyonEUR": np.nan,
            },
        ]
    )
    df = pd.concat([df, bozuk_kayitlar], ignore_index=True)

    # 6) Yinelenen (duplicate) satırlar
    tekrar_satirlar = df.iloc[[7, 52, 134]].copy()
    df = pd.concat([df, tekrar_satirlar], ignore_index=True)

    return df


def main() -> None:
    os.makedirs("data", exist_ok=True)
    df = sentetik_veri_olustur(seed=42)
    cikti_yolu = os.path.join("data", "super_lig_oyuncular.csv")
    df.to_csv(cikti_yolu, index=False, encoding="utf-8-sig")
    print(f"Veri seti oluşturuldu: {cikti_yolu}")
    print(f"Toplam satır sayısı: {len(df)}, Sütun sayısı: {df.shape[1]}")


if __name__ == "__main__":
    main()
