
import streamlit as st
import psycopg
import pandas as pd

import os
from dotenv import load_dotenv

load_dotenv()

st.set_page_config(
    page_title="Müşteri Sınıflandırma Sistemi",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Müşteri Sınıflandırma Sistemi")
st.write("Random Forest ile müşteri analizi")

try:
    conn = psycopg.connect(
        host="db",
        port="5432",
        dbname="MusteriSiniflandirma",
        user="postgres",
        password=os.getenv("DB_PASSWORD")
    )

    musteriler = pd.read_sql(
        "SELECT * FROM musteriler ORDER BY musteri_id",
        conn
    )

    tahminler = pd.read_sql(
        "SELECT * FROM model_tahminleri",
        conn
    )

    conn.close()

    st.success("Veritabanı bağlantısı başarılı!")

    col1, col2, col3 = st.columns(3)

    col1.metric("Toplam Müşteri", len(musteriler))
    col2.metric("Toplam Tahmin", len(tahminler))
    col3.metric(
        "Sadık Müşteri",
        len(musteriler[musteriler["musteri_grubu"] == "Sadik"])
    )

    st.subheader("Müşteri Grupları")

    grup_sayilari = musteriler["musteri_grubu"].value_counts()
    st.bar_chart(grup_sayilari)

    st.subheader("Müşteri Kayıtları")
    st.dataframe(musteriler, use_container_width=True)

    st.subheader("Model Tahminleri")
    st.dataframe(tahminler, use_container_width=True)

except Exception as e:
    st.error(f"Bir hata oluştu: {e}")
