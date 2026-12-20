
import psycopg
import pandas as pd
import random

import os
from dotenv import load_dotenv

load_dotenv()

# PostgreSQL veritabani baglantisi
conn = psycopg.connect(
    host="localhost",
    port="5432",
    dbname="MusteriSiniflandirma",
    user="postgres",
   password=os.getenv("DB_PASSWORD")
)

print("Veritabani baglantisi basarili!")

# Yapay musteri verileri olustur
random.seed(42)

isimler = [
    "Musteri_A",
    "Musteri_B",
    "Musteri_C",
    "Musteri_D",
    "Musteri_E"
]

yeni_kayitlar = []

for i in range(150):
    yas = random.randint(18, 65)
    aylik_gelir = random.randint(12000, 80000)
    alisveris_sayisi = random.randint(1, 20)

    if aylik_gelir >= 40000 and alisveris_sayisi >= 7:
        musteri_grubu = "Sadik"

    elif aylik_gelir < 20000 and alisveris_sayisi <= 3:
        musteri_grubu = "Riskli"

    else:
        musteri_grubu = "Normal"

    isim = random.choice(isimler)
    telefon = f"ORNEK_{i + 1:03d}"

    yeni_kayitlar.append((
        isim,
        yas,
        aylik_gelir,
        telefon,
        alisveris_sayisi,
        musteri_grubu
    ))

# Ek 45 musteri olustur
ek_kayitlar = []

# 10 Normal musteri
for i in range(10):
    ek_kayitlar.append((
        "Ek_Normal",
        random.randint(25, 60),
        25000,
        f"EK_NORMAL_{i + 1:03d}",
        5,
        "Normal"
    ))

# 25 Riskli musteri
for i in range(25):
    ek_kayitlar.append((
        "Ek_Riskli",
        random.randint(18, 65),
        15000,
        f"EK_RISKLI_{i + 1:03d}",
        2,
        "Riskli"
    ))

# 10 Sadik musteri
for i in range(10):
    ek_kayitlar.append((
        "Ek_Sadik",
        random.randint(25, 60),
        50000,
        f"EK_SADIK_{i + 1:03d}",
        10,
        "Sadik"
    ))

# Ek 45 kaydi listeye ekle
yeni_kayitlar.extend(ek_kayitlar)

print("Eklenen yeni musteri sayisi:", len(ek_kayitlar))


# Yapay kayitlari veritabanina ekle
with conn.cursor() as cur:
    cur.executemany(
        """
        INSERT INTO musteriler
        (isim, yas, aylik_gelir, telefon_numarasi,
         alisveris_sayisi, musteri_grubu)
        VALUES (%s, %s, %s, %s, %s, %s)
        ON CONFLICT (telefon_numarasi) DO NOTHING
        """,
        yeni_kayitlar
    )

conn.commit()

print("Yapay musteri kayitlari eklendi!")

# Veritabanindaki tum musterileri oku
with conn.cursor() as cur:
    cur.execute("""
        SELECT musteri_id, isim, yas, aylik_gelir,
               alisveris_sayisi, musteri_grubu
        FROM musteriler
        ORDER BY musteri_id
    """)

    kayitlar = cur.fetchall()

# Verileri Pandas tablosuna aktar
veriler = pd.DataFrame(
    kayitlar,
    columns=[
        "musteri_id",
        "isim",
        "yas",
        "aylik_gelir",
        "alisveris_sayisi",
        "musteri_grubu"
    ]
)

print("\n--- PANDAS ILE OKUNAN VERILER ---")
print(veriler.to_string(index=False))

print("\nToplam musteri sayisi:", len(veriler))

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Modelin kullanacagi ozellikler
X = veriler[[
    "yas",
    "aylik_gelir",
    "alisveris_sayisi"
]]

# Modelin tahmin edecegi hedef
y = veriler["musteri_grubu"]

# Verileri egitim ve test olarak ayir
X_egitim, X_test, y_egitim, y_test = train_test_split(
    X,
    y,
    test_size=0.20,
    random_state=42,
    stratify=y
)

print("\nEgitim verisi sayisi:", len(X_egitim))
print("Test verisi sayisi:", len(X_test))

# Random Forest modelini olustur
model = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)

# Modeli egit
model.fit(X_egitim, y_egitim)

print("\nModel egitimi tamamlandi!")

# Test verileriyle tahmin yap
tahminler = model.predict(X_test)

# Basari oranini hesapla
accuracy = accuracy_score(y_test, tahminler)

print("\n--- MODEL DEGERLENDIRME ---")
print("Dogru tahmin orani:", accuracy)

print("\nSiniflandirma raporu:")
print(classification_report(
    y_test,
    tahminler,
    zero_division=0
))

# Model tahminlerini veritabanina kaydet
tahmin_kayitlari = []

for musteri_id, gercek, tahmin in zip(
    veriler.loc[X_test.index, "musteri_id"],
    y_test,
    tahminler
):
    dogru_mu = gercek == tahmin

    tahmin_kayitlari.append((
        int(musteri_id),
        str(gercek),
        str(tahmin),
        bool(dogru_mu)
    ))
#modelimizin ürettiği tahminleri PostgreSQL veritabanına kaydetmek
with conn.cursor() as cur:
    cur.executemany("""
        INSERT INTO model_tahminleri
        (musteri_id, gercek_grup, tahmin_edilen_grup, dogru_mu)
        VALUES (%s, %s, %s, %s)
    """, tahmin_kayitlari)
conn.commit()



print("\nModel tahminleri veritabanina kaydedildi!")
print("Kaydedilen tahmin sayisi:", len(tahmin_kayitlari))
# Veritabani baglantisini kapat
conn.close()

print("\nVeritabani baglantisi kapatildi.")
