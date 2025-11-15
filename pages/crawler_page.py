import streamlit as st
import pandas as pd
import io
import time
import os
import re

# ============================================================
# 🔧 CLEANING FUNGSI
# ============================================================

def clean_text(text):
    if pd.isna(text):
        return ""
    text = str(text)
    text = text.replace("\n", " ").replace("\r", " ").replace("\t", " ")
    try:
        text = text.encode("latin1", "ignore").decode("utf-8", "ignore")
    except:
        pass
    text = re.sub(r"\s+", " ", text)
    return text.strip()


# ============================================================
# KONFIGURASI
# ============================================================

st.set_page_config(page_title="JobVision - Web Crawling Indonesia",
                   page_icon="🔍", layout="wide")

# ============================================================
# HEADER
# ============================================================

st.markdown("""
    <div style="background: linear-gradient(90deg, #007bff 0%, #00b4d8 100%);
                padding: 55px; border-radius: 15px; text-align: center; color: white;
                box-shadow: 0px 6px 18px rgba(0,0,0,0.2); margin-bottom: 30px;">
        <h1 style="margin-bottom: 0;">🔍 JobVision - Web Crawling Indonesia</h1>
        <h4 style="margin-top: 5px;">Menelusuri dan Menganalisis Lowongan Kerja Berdasarkan Kata Kunci</h4>
    </div>
""", unsafe_allow_html=True)


# ============================================================
# DESKRIPSI
# ============================================================

st.markdown("""
<div style="background-color: #f8fbff; padding: 20px; border-radius: 10px; 
            border-left: 6px solid #007bff; box-shadow: 0px 2px 10px rgba(0,0,0,0.05);">
JobVision memungkinkan pengguna untuk <b>menelusuri dan menganalisis data lowongan pekerjaan</b> 
berdasarkan kata kunci tertentu. Sistem ini membantu menemukan tren pekerjaan, perusahaan aktif, 
dan bidang populer di Indonesia secara <i>real-time</i>.
</div>
""", unsafe_allow_html=True)


# ============================================================
# LANGKAH
# ============================================================

st.markdown("""
<div style="background-color: #eef6ff; padding: 20px; border-radius: 10px; 
            border-left: 5px solid #007bff; box-shadow: 0px 2px 8px rgba(0,0,0,0.05);">
<h4>📘 Langkah Penggunaan</h4>
<ol>
<li>Masukkan <b>kata kunci</b> pekerjaan yang ingin kamu analisis.</li>
<li>Klik tombol <b>Mulai Crawling</b>.</li>
<li>Unduh hasil CSV jika diperlukan.</li>
</ol>
</div>
""", unsafe_allow_html=True)


# ============================================================
# LOAD CSV
# ============================================================

data_path = os.path.join("data", "all.csv")

if not os.path.exists(data_path):
    st.error("❌ File data tidak ditemukan.")
    st.stop()

data = pd.read_csv(data_path, encoding="latin1", on_bad_lines="skip")
data.columns = [c.strip().lower() for c in data.columns]

text_cols = [c for c in data.columns if data[c].dtype == "object"]

for c in text_cols:
    data[c] = data[c].astype(str).apply(clean_text)


# ============================================================
# INPUT KATA KUNCI
# ============================================================

st.markdown("""
<div style="background-color: #f0f7ff; padding: 20px; border-radius: 12px;">
<h4 style="color:#007bff;">🎯 Pencarian Berdasarkan Kata Kunci</h4>
</div>
""", unsafe_allow_html=True)

keyword = st.text_input("🔎 Masukkan Kata Kunci (contoh: IT, marketing, data):", "")


# ============================================================
# TOMBOL CRAWLING
# ============================================================

if st.button("🚀 Mulai Crawling", use_container_width=True):

    if keyword.strip() == "":
        st.warning("⚠️ Masukkan kata kunci.")
        st.stop()

    with st.spinner(f"🔎 Sedang menelusuri data '{keyword}'..."):
        time.sleep(1)

        df_filtered = data.copy()

        mask = df_filtered[text_cols].apply(
            lambda col: col.astype(str).str.contains(keyword, case=False, na=False)
        )
        df_filtered = df_filtered[mask.any(axis=1)]

        if df_filtered.empty:
            st.warning("⚠️ Tidak ada data ditemukan.")
            st.stop()

        st.success(f"✅ {len(df_filtered)} lowongan ditemukan!")
        st.dataframe(df_filtered.head(30), use_container_width=True)

        # ============================================================
        # VISUALISASI
        # ============================================================

        st.markdown("<br><h3>📊 Analisis Tren Berdasarkan Kata Kunci</h3>", unsafe_allow_html=True)
        colA, colB = st.columns(2)

        col_location = next((c for c in data.columns if "location" in c), None)
        col_category = next((c for c in data.columns if "category" in c or "type" in c), None)

        with colA:
            if col_location:
                st.bar_chart(df_filtered[col_location].value_counts().head(10))

        with colB:
            if col_category:
                st.bar_chart(df_filtered[col_category].value_counts().head(10))


        # ============================================================
        # DOWNLOAD CSV UTAMA
        # ============================================================

        csv_buffer = io.StringIO()
        df_filtered.to_csv(csv_buffer, index=False, encoding="utf-8-sig")

        st.download_button(
            "⬇️ Unduh Hasil Crawling (CSV)",
            csv_buffer.getvalue(),
            file_name=f"jobvision_keyword_{keyword}.csv",
            mime="text/csv",
            use_container_width=True
        )

else:
    st.info("Masukkan kata kunci lalu klik *Mulai Crawling*.")