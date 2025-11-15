import streamlit as st

# Konfigurasi halaman
st.set_page_config(
    page_title="JobVision",
    page_icon="💼",
    layout="wide"
)

# HEADER
st.markdown("""
    <div style="background: linear-gradient(90deg, #007bff 0%, #00b4d8 100%);
                padding: 60px; border-radius: 15px; text-align: center; color: white;
                box-shadow: 0px 4px 15px rgba(0,0,0,0.2);">
        <h1 style="font-size: 3em; margin-bottom: 0;">💼 JobVision</h1>
        <h4 style="font-weight: 400;">Web Crawling · Data Analytics · Insight Visualization</h4>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# DESKRIPSI UTAMA
st.markdown("""
    <div style="background-color: #f8fbff; padding: 30px; border-radius: 12px;
                border-left: 6px solid #007bff; box-shadow: 0px 4px 12px rgba(0,0,0,0.05);">
        <h3>✨ Tentang <b>JobVision</b></h3>
        <p style="text-align: justify; font-size: 16px;">
        <b>JobVision - Web Crawling Indonesia</b> merupakan sistem pengumpulan dan analisis data lowongan kerja dari berbagai situs pencari kerja publik di <b>Indonesia</b>.
        Melalui teknologi <i>web crawling</i>, sistem ini secara otomatis mengumpulkan ribuan data pekerjaan dari berbagai sumber.
        </p>
        <p style="text-align: justify; font-size: 16px;">
        Pengguna dapat melihat <b>tren posisi yang paling banyak dicari</b>, 
        <b>perusahaan yang paling aktif merekrut</b>, serta <b>kisaran gaji rata-rata</b> di berbagai bidang pekerjaan.
        </p>
        <p style="text-align: justify; font-size: 16px;">
        Data yang ditampilkan disajikan secara interaktif dalam bentuk <b>tabel dan grafik</b> 
        yang menggambarkan persebaran lowongan berdasarkan <b>kata kunci populer</b>.
        </p>
        <p style="text-align: justify; font-size: 16px;">
        Dengan demikian, <b>JobVision</b> membantu pencari kerja, perusahaan, maupun peneliti pasar tenaga kerja 
        untuk memahami <b>dinamika industri</b> dan <b>kebutuhan keterampilan terkini</b> secara berbasis data nyata.
        </p>
    </div>
""", unsafe_allow_html=True)

st.markdown("<br><br>", unsafe_allow_html=True)

# CTA
st.markdown("""
    <div style="text-align:center;">
        <h4>Siap memulai eksplorasi data pekerjaan di Indonesia?</h4>
    </div>
""", unsafe_allow_html=True)

st.markdown("<div style='text-align:center;'>", unsafe_allow_html=True)
if st.button("🚀 Buka Halaman Web Crawling"):
    st.switch_page("pages/crawler_page.py")
st.markdown("</div>", unsafe_allow_html=True)

st.sidebar.success("Gunakan menu di kiri untuk membuka halaman analisis atau web crawling.")
