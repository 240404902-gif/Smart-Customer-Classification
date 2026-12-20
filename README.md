# Musteri Siniflandirma Projesi

## Proje Hakkinda

Bu proje, PostgreSQL veritabani ve Python kullanilarak musteri verilerinin makine ogrenmesi yontemiyle siniflandirilmasini amaclamaktadir.

Projede musteriler; yas, aylik gelir ve alisveris sayisi gibi ozellikler kullanilarak **Normal, Riskli ve Sadik** gruplarina ayrilmaktadir.

Siniflandirma isleminde Random Forest algoritmasi kullanilmistir. Modelin tahmin sonuclari PostgreSQL veritabanina kaydedilmekte ve Streamlit arayuzu uzerinden goruntulenebilmektedir.

## Kullanilan Teknolojiler

- Python
- PostgreSQL
- Pandas
- Scikit-learn
- Psycopg
- Streamlit
- Docker
- Docker Compose

## Proje Dosyalari

| Dosya | Aciklama |
|---|---|
| `main.py` | Veritabanindan verileri alir, modeli egitir ve tahminleri kaydeder. |
| `app.py` | Streamlit arayuzunu olusturur. |
| `Dockerfile` | Uygulama icin Docker imajini olusturur. |
| `docker-compose.yml` | Veritabani ve uygulama servislerini yonetir. |
| `.gitignore` | Gereksiz ve gizli dosyalarin Git'e eklenmesini engeller. |

## Veritabani Yapisi

Projede PostgreSQL uzerinde iki tablo bulunmaktadir:

- **musteriler:** Musteri bilgilerini ve musteri gruplarini tutar.
- **model_tahminleri:** Makine ogrenmesi modelinin tahmin sonuclarini saklar.

## Makine Ogrenmesi Sureci

1. PostgreSQL veritabanindan musteri verileri alinir.
2. Veriler Pandas ile hazirlanir.
3. Veriler egitim ve test kumelerine ayrilir.
4. Random Forest algoritmasi egitilir.
5. Modelin performansi olculur.
